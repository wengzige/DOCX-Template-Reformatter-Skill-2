# DOCX Template Reformatter Skill

Template-based DOCX report formatting for Word documents.  
将“原始报告.docx”按“模板.docx”一键排版，适合调研报告、公文、总结材料等文档整理。

## What This Skill Does

- Reformat a raw DOCX with the layout and styles from a template DOCX
- Keep heading hierarchy and improve image placement stability
- Optionally normalize inconsistent template heading fonts by first occurrence
- Generate a new output file without overwriting the source report

## Search Keywords

`docx template formatting`, `word template formatter`, `python-docx`, `document style transfer`, `report formatting`, `docx reformatter`, `Word 模板排版`, `DOCX 套版`, `调研报告排版`, `公文排版`, `报告格式统一`, `批量文档格式化`

## Quick Start

Run from repository root:

```powershell
python skills/docx-template-reformatter/scripts/format_docx_report.py --template "template.docx" --input "raw.docx" --output "formatted.docx"
```

Normalize template headings first, then format:

```powershell
python skills/docx-template-reformatter/scripts/format_docx_report.py --template "template.docx" --input "raw.docx" --output "formatted.docx" --normalize-template-headings
```

Optional flags:

- `--strict-match`: strict paragraph matching
- `--sync-image-width`: force output images to use template first-image width

## File Structure

- `SKILL.md`: trigger and workflow instructions for Codex
- `scripts/format_docx_report.py`: one-command entry point
- `references/troubleshooting.md`: common issues and fixes
- `agents/openai.yaml`: skill metadata

## Notes

- This skill is designed for Codex skill workflows.
- The formatter script calls `docx_reformatter.py` from the parent repository root.
