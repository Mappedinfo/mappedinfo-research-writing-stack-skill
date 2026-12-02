# 演示已有写作栈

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

##传播用一句话

这套工具把 Zotero 作为文献和 citekey 权威源，把 Obsidian 作为日常综述写作界面，把 MarkTex 作为本地 `latexmk` 论文级 PDF 编译面板；用户平时只写 `[@citekey]`，需要投稿级输出时再生成 `.bib` 和 PDF。
