---
name: mappedinfo-research-writing-stack
description: "安装、更新、验证或排查 Local Zotero Bridge、Local Zotero Mirror 与 MarkTex 的桌面集成，也可演示完整的 Zotero→Obsidian→PDF 流程。根据用户要维护的组件选择指南；一般引文排版、论文写作或单个 LaTeX 命令由当前任务处理。"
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

## 选择工作入口

按请求的结果打开一份对应指南，沿用现有安装和当前故障位置。

| 请求 | 读取与停止位置 |
|---|---|
| 安装、升级或首次打通组件 | [安装矩阵](references/install-matrix.md)。只需更新一个组件时直接读取 [Bridge](references/bridge.md)、[Mirror](references/mirror.md) 或 [MarkTex](references/marktex.md) 的一份指南。新建整套环境可沿用矩阵中的端到端顺序。 |
| 复核配置或诊断同步、引文、编译故障 | [本地检查与故障定位](references/diagnose.md)。先验证现状，只对故障所属组件采取已授权的修复。 |
| 展示已配置系统的写作流程 | [演示验收](references/demo.md)。用可读 citekey 走通用户要求展示的步骤。 |

只要一条 BibTeX、APA 引文或普通 LaTeX 解释时，直接完成该操作。触发本技能的条件是处理上述集成本身。
