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

## 组件边界

- Obsidian Markdown remains clean; rendered citations, references panels, and
  MarkTex output are virtual or generated artifacts.
- Local Zotero Mirror owns Obsidian-side citation rendering, current-citation
  panel, APA/BibTeX copy, and `.bib` export.
