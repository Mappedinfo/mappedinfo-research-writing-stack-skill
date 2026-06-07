---
name: mappedinfo-research-writing-stack
description: >
  Install, update, validate, demonstrate, or troubleshoot the Mappedinfo
  research writing stack: Local Zotero Bridge, Local Zotero Mirror, and MarkTex.
  Use when the user mentions spreading or onboarding these tools, Zotero XPI,
  BRAT installation, Obsidian citation rendering, citekeys, APA/BibTeX export,
  MarkTex, latexmk, MacTeX/TeX Live, or a Zotero-to-Obsidian-to-PDF writing
  workflow.
---

# Mappedinfo Research Writing Stack

This skill helps set up and explain the three-tool writing workflow:

```text
Zotero library
-> Local Zotero Bridge
-> Local Zotero Mirror in Obsidian
-> same-note .bib export
-> MarkTex latexmk PDF workbench
```

## Repositories

- Zotero: `https://github.com/Mappedinfo/local-zotero-bridge`
- Obsidian Zotero sync: `https://github.com/Mappedinfo/local-zotero-mirror`
- Obsidian LaTeX/PDF workbench: `https://github.com/Mappedinfo/MarkTex`

Before installing, query GitHub Releases for the latest versions. Treat these
as minimum known-good versions from the first public stack: Bridge `0.2.17`,
Mirror `0.1.12`, MarkTex `0.1.5`.

## Operating Rules

- Keep Zotero item keys internal. User-facing writing uses citekeys only.
- Never disable unrelated Zotero plugins while updating Local Zotero Bridge.
- Obsidian Markdown remains clean; rendered citations, references panels, and
  MarkTex output are virtual or generated artifacts.
- Local Zotero Mirror owns Obsidian-side citation rendering, current-citation
  panel, APA/BibTeX copy, and `.bib` export.
- MarkTex does not depend on Zotero APIs. It reads the current note and a
  same-directory `.bib`, then compiles with local `latexmk -xelatex`.
- MarkTex must not embed cache PDFs in an iframe. Open generated PDFs through
  Obsidian native tabs when indexed, or through the local filesystem.

## Quick Workflow

1. Identify the target vault and confirm this is desktop Obsidian.
2. Install Zotero Bridge from the latest GitHub Release `.xpi`.
3. Verify Bridge at `http://127.0.0.1:23119/obsidian-zotero/status`.
4. Install BRAT in Obsidian if needed.
5. Add BRAT beta plugins:
   - `https://github.com/Mappedinfo/local-zotero-mirror`
   - `https://github.com/Mappedinfo/MarkTex`
6. Reload Obsidian and verify plugin manifests inside `.obsidian/plugins/`.
7. In Local Zotero Mirror, run `Sync Zotero Library`.
8. In a note, write `[@citekey]`; verify Live Preview / Reading Mode and the
   current-citation panel.
9. Use Mirror to `Copy APA`, `Copy BibTeX`, or `Save .bib`.
10. Open MarkTex Workbench, save/compile the note, then open the generated PDF.

For detailed install, update, demo, and troubleshooting steps, read
`references/install-matrix.md`.

## Fast Local Check

Use the bundled checker when a vault path is known:

```bash
python3 /Users/shiqi/.codex/skills/mappedinfo-research-writing-stack/scripts/check_local_stack.py \
  --vault /path/to/vault
```

The checker reports:

- Local Zotero Bridge status and schema.
- Installed Obsidian plugin versions.
- BRAT presence.
- `latexmk` detection.
- Common next actions.

## Acceptance Demo

Use one Zotero item with a readable citekey. A successful demo has all of:

- `GET /obsidian-zotero/status` returns JSON with `ok: true`.
- Local Zotero Mirror sync creates or updates a paper note.
- `[@citekey]` renders as APA parenthetical citation.
- The current-citation panel lists the paper and can open note/Zotero/PDF when
  links exist.
- `Save .bib` creates `<note-basename>.bib` next to the current note.
- MarkTex generates LaTeX containing `\parencite{citekey}` and compiles a PDF
  with `biblatex-apa + biber`.

## When Something Fails

First run the fast local check. Then inspect only the relevant layer:

- Bridge unreachable: Zotero not running, Bridge disabled, wrong port, or XPI
  install failed.
- Missing citekey: Bridge did not expose a citation key and the generated
  readable citekey/aliases need re-sync.
- Obsidian buttons disabled: Mirror index or paper note link fields are missing;
  run a sync and inspect `.obsidian-zotero-index.json`.
- MarkTex PDF missing: compile failed; open build folder and inspect `main.log`.
- MarkTex PDF exists but won't open: use filesystem open path, not iframe.

