# Install Matrix

Use this file when installing, validating, updating, or explaining the stack to
another user.

## Components

| Component | Role | Install path | Update path | Minimum known-good |
|---|---|---|---|---|
| Local Zotero Bridge | Zotero metadata, citekeys, APA/CSL, BibTeX, note writeback endpoint | Zotero `.xpi` | Zotero Add-ons via `updates.json` | `0.2.17` |
| Local Zotero Mirror | Obsidian sync, citation rendering, current-citation panel, APA/BibTeX export | BRAT | BRAT from GitHub Release | `0.1.12` |
| MarkTex | Obsidian LaTeX source and local PDF workbench | BRAT | BRAT from GitHub Release | `0.1.5` |

Always check GitHub Releases first:

```bash
gh release view --repo Mappedinfo/local-zotero-bridge --json tagName,assets,url
gh release view --repo Mappedinfo/local-zotero-mirror --json tagName,assets,url
gh release view --repo Mappedinfo/MarkTex --json tagName,assets,url
```

If `gh` is unavailable, open the repository Releases page in a browser.

## Prerequisites

- Desktop Zotero 7 or compatible newer desktop Zotero.
- Desktop Obsidian.
- BRAT community plugin for Obsidian beta plugin installation.
- Better BibTeX is recommended but not mandatory; Bridge can generate readable
  citekeys if Zotero has no explicit `Citation Key`.
- For MarkTex PDF compilation: MacTeX/TeX Live with `latexmk`, `xelatex`,
  `biber`, and APA biblatex packages.

Check TeX locally:

```bash
/Library/TeX/texbin/latexmk -v
latexmk -v
biber --version
xelatex --version
```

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

## Obsidian Mirror Install

1. Install BRAT if it is missing.
2. In BRAT, add:

```text
https://github.com/Mappedinfo/local-zotero-mirror
```

3. Enable `Local Zotero Mirror` in Community Plugins.
4. Open settings and confirm Bridge URL:

```text
http://127.0.0.1:23119/obsidian-zotero
```

5. Run command: `Sync Zotero Library`.
6. Verify a paper note exists and the local index exists. The default index may
   be under the configured Zotero sync folder, for example:

```text
知识库/Zotero同步资料/.obsidian-zotero-index.json
```

Mirror acceptance checks:

- `[@citekey]` renders in Reading Mode.
- Live Preview visually renders citations while preserving Markdown source.
- The current-citation panel lists cited papers.
- Panel buttons are enabled when note/Zotero/PDF links exist.
- `Copy APA`, `Copy BibTeX`, and `Save .bib` work for the current note.

## MarkTex Install

1. In BRAT, add:

```text
https://github.com/Mappedinfo/MarkTex
```

2. Enable `MarkTex` in Community Plugins.
3. Open MarkTex settings.
4. Leave `latexmk path` blank for auto-detection, or set:

```text
/Library/TeX/texbin/latexmk
```

5. Open a Markdown note.
6. Use Local Zotero Mirror `Save .bib` so the note has a same-directory
   `<note-basename>.bib`.
7. Open `MarkTex Workbench`.
8. Save or run `Compile Current Note with MarkTex`.
9. Use `Open PDF` or `Reveal Build`.

MarkTex acceptance checks:

- LaTeX source updates when the note changes.
- Pandoc citations become `\parencite{key}` or `\parencite{a,b}`.
- The preamble uses `\usepackage[style=apa,backend=biber]{biblatex}` when a
  bibliography is available.
- The build folder is under `.obsidian/marktex-cache/<hash>/`.
- PDF opens without iframe-based Obsidian `origin` errors.

## End-to-End Demo Script

Use a note with one known citekey:

```markdown
This is a claim [@DakarCulturalCenter2026].
```

Expected:

1. Mirror renders `(Title/Author, Year)` in Live Preview or Reading Mode.
2. Current-citation panel lists the item and APA reference.
3. `Save .bib` creates a `.bib` next to the note.
4. MarkTex LaTeX contains:

```tex
\parencite{DakarCulturalCenter2026}
```

5. PDF compiles with APA-style citation and References.

## Troubleshooting

### Bridge unreachable

- Make sure Zotero is open.
- Check Zotero Add-ons and enable `Local Zotero Bridge`.
- Visit `http://127.0.0.1:23119/obsidian-zotero/status`.
- If another Zotero plugin stopped working after update, do not accept that as
  normal; the Bridge update flow should not disable other add-ons.

### Citation is `[missing: citekey]`

- Run Mirror sync.
- Check whether Bridge `/citations` can resolve the citekey.
- Inspect the index for `citation.citekey` and `citation.aliases`.
- User-facing citekeys should be readable keys, not raw Zotero item keys such as
  `GJWEZCYB`.

### Current-citation buttons disabled

- Run Mirror sync.
- Check the index entry by `itemKey`, `citekey`, and aliases.
- Confirm paper note frontmatter has `zotero_uri` and `pdf_uri` when available.
- Missing targets should be visibly disabled, not fake clickable.

### APA/BibTeX export missing

- Bridge may be offline; Mirror can use cached index where possible.
- Missing BibTeX means the cited item lacks `citation.bibtex` in cache or Bridge
  response.
- Export only resolved current-note citations and show the missing citekeys.

### MarkTex compile timeout

- Open build folder.
- Inspect `main.log`.
- Confirm `latexmk`, `xelatex`, and `biber` are installed.
- Confirm same-note `.bib` exists and contains cited keys.
- If Chinese fails, prefer TeX Live Fandol fonts available in TeX Live.

### MarkTex PDF exists but Open PDF fails

- The PDF may be under `.obsidian/marktex-cache`, which Obsidian may not index.
- Open it from the filesystem path instead of via Obsidian vault lookup.
- Do not reintroduce iframe PDF embedding in the Workbench.

##传播用一句话

这套工具把 Zotero 作为文献和 citekey 权威源，把 Obsidian 作为日常综述写作界面，把 MarkTex 作为本地 `latexmk` 论文级 PDF 编译面板；用户平时只写 `[@citekey]`，需要投稿级输出时再生成 `.bib` 和 PDF。

