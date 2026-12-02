# 本地安装状态与故障定位

从技能目录运行下面的只读检查。

## Fast Local Check

Use the bundled checker when a vault path is known:

```bash
python3 scripts/check_local_stack.py \
  --vault /path/to/vault
```

The checker reports:

- Local Zotero Bridge status and schema.
- Installed Obsidian plugin versions.
- BRAT presence.
- `latexmk` detection.
- Common next actions.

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
