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

## 组件边界

- MarkTex does not depend on Zotero APIs. It reads the current note and a
  same-directory `.bib`, then compiles with local `latexmk -xelatex`.
- MarkTex must not embed cache PDFs in an iframe. Open generated PDFs through
  Obsidian native tabs when indexed, or through the local filesystem.
