## Zotero Bridge Install

1. Download the latest `local-zotero-bridge-*.xpi` from
   `https://github.com/Mappedinfo/local-zotero-bridge/releases`.
2. In Zotero, open Add-ons.
3. Install the `.xpi` from file.
4. Keep unrelated Zotero plugins enabled. Do not bulk-disable plugins as part of
   this update.
5. Restart Zotero if the add-on manager asks.
6. Verify:

```bash
curl -s http://127.0.0.1:23119/obsidian-zotero/status
```

Expected shape:

```json
{
  "ok": true,
  "plugin": "Local Zotero Bridge",
  "version": "...",
  "schemaVersion": 3
}
```

Bridge update health:

- `manifest.json` must have the release version.
- `applications.zotero.update_url` must point to
  `https://raw.githubusercontent.com/Mappedinfo/local-zotero-bridge/main/updates.json`.
- `updates.json` must point to the release `.xpi` and include the final
  SHA-256 hash.

## 组件边界

- Keep Zotero item keys internal. User-facing writing uses citekeys only.
- Never disable unrelated Zotero plugins while updating Local Zotero Bridge.
