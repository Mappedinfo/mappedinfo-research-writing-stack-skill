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

## 按所需组件继续

1. [安装与核验 Local Zotero Bridge](bridge.md)
2. [安装与核验 Local Zotero Mirror](mirror.md)
3. [安装与核验 MarkTex](marktex.md)

完整写作流程依次连接上述三个组件；更新一个组件时直接读取该组件。已配置的系统去[演示验收](demo.md)，故障去[本地检查与故障定位](diagnose.md)。
