#!/usr/bin/env python3
"""Check a local Mappedinfo research writing stack installation."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


DEFAULT_BRIDGE_URL = "http://127.0.0.1:23119/obsidian-zotero"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, help="Obsidian vault path")
    parser.add_argument("--bridge-url", default=DEFAULT_BRIDGE_URL)
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args()

    report = {
        "bridge": check_bridge(args.bridge_url),
        "latexmk": check_latexmk(),
        "obsidian": check_obsidian(args.vault) if args.vault else {"ok": None, "message": "No vault path supplied."},
    }

    if args.json:
      print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
      print_human(report)
    return 0 if report_is_ok(report) else 1


def check_bridge(base_url: str) -> dict[str, Any]:
    status_url = base_url.rstrip("/") + "/status"
    try:
        with urllib.request.urlopen(status_url, timeout=2) as response:
            data = json.loads(response.read().decode("utf-8"))
        return {
            "ok": bool(data.get("ok")),
            "url": status_url,
            "version": data.get("version"),
            "schemaVersion": data.get("schemaVersion"),
            "plugin": data.get("plugin"),
        }
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as error:
        message = str(error)
        if "Operation not permitted" in message:
            next_step = "The runner may be sandboxed; retry from an unsandboxed shell with Zotero open."
        else:
            next_step = "Open Zotero, enable Local Zotero Bridge, then retry /status."
        return {
            "ok": False,
            "url": status_url,
            "error": message,
            "next": next_step,
        }


def check_latexmk() -> dict[str, Any]:
    candidates = [
        Path("/Library/TeX/texbin/latexmk"),
        Path(shutil.which("latexmk") or ""),
    ]
    found = []
    for candidate in candidates:
        if candidate and candidate.exists() and str(candidate) not in found:
            found.append(str(candidate))
    return {
        "ok": bool(found),
        "paths": found,
        "next": None if found else "Install MacTeX/TeX Live or set MarkTex latexmk path.",
    }


def check_obsidian(vault: Path) -> dict[str, Any]:
    plugins_dir = vault / ".obsidian" / "plugins"
    community_plugins = vault / ".obsidian" / "community-plugins.json"
    mirror = read_manifest(plugins_dir / "local-zotero-mirror" / "manifest.json")
    marktex = read_manifest(plugins_dir / "marktex" / "manifest.json")
    brat = detect_brat(plugins_dir, community_plugins)
    return {
        "ok": bool(mirror.get("ok") and marktex.get("ok")),
        "vault": str(vault),
        "brat": brat,
        "localZoteroMirror": mirror,
        "marktex": marktex,
    }


def read_manifest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"ok": False, "path": str(path), "next": "Install/enable this Obsidian plugin."}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return {
            "ok": True,
            "path": str(path),
            "id": data.get("id"),
            "name": data.get("name"),
            "version": data.get("version"),
        }
    except (OSError, json.JSONDecodeError) as error:
        return {"ok": False, "path": str(path), "error": str(error)}


def detect_brat(plugins_dir: Path, community_plugins: Path) -> dict[str, Any]:
    paths = [
        plugins_dir / "obsidian42-brat",
        plugins_dir / "brat",
    ]
    installed_path = next((path for path in paths if path.exists()), None)
    enabled = None
    if community_plugins.exists():
        try:
            plugins = json.loads(community_plugins.read_text(encoding="utf-8"))
            enabled = "obsidian42-brat" in plugins or "brat" in plugins
        except (OSError, json.JSONDecodeError):
            enabled = None
    return {
        "ok": bool(installed_path),
        "path": str(installed_path) if installed_path else None,
        "enabled": enabled,
        "next": None if installed_path else "Install BRAT to manage beta plugin updates.",
    }


def report_is_ok(report: dict[str, Any]) -> bool:
    return bool(
        report["bridge"].get("ok")
        and report["latexmk"].get("ok")
        and (report["obsidian"].get("ok") is not False)
    )


def print_human(report: dict[str, Any]) -> None:
    print("Mappedinfo Research Writing Stack Check")
    print("")
    print_status("Zotero Bridge", report["bridge"])
    print_status("latexmk", report["latexmk"])
    obsidian = report["obsidian"]
    if obsidian.get("ok") is None:
        print(f"Obsidian vault: SKIP - {obsidian.get('message')}")
    else:
        print(f"Obsidian vault: {state(obsidian)} - {obsidian.get('vault')}")
        print_status("  BRAT", obsidian["brat"])
        print_status("  Local Zotero Mirror", obsidian["localZoteroMirror"])
        print_status("  MarkTex", obsidian["marktex"])


def print_status(label: str, data: dict[str, Any]) -> None:
    detail = data.get("version") or ", ".join(data.get("paths", [])) or data.get("url") or data.get("path") or ""
    print(f"{label}: {state(data)}" + (f" - {detail}" if detail else ""))
    if data.get("error"):
        print(f"  error: {data['error']}")
    if data.get("next"):
        print(f"  next: {data['next']}")


def state(data: dict[str, Any]) -> str:
    return "OK" if data.get("ok") else "FAIL"


if __name__ == "__main__":
    sys.exit(main())
