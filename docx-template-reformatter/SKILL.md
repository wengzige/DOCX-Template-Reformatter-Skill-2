---
name: docx-template-reformatter
description: Reformat unformatted DOCX reports using a provided DOCX template while preserving stable image placement and heading hierarchy. Use when handling a template DOCX plus a raw report DOCX, when users ask for template-style formatting, or when a template has inconsistent heading fonts that should be normalized by first occurrence.
---

# DOCX Template Reformatter

## Overview
Apply a DOCX template layout and style to an unformatted report DOCX. Optionally normalize same-level heading fonts in the template before formatting.

## Workflow
1. Confirm two input files: a template DOCX and a raw DOCX report.
2. Optionally normalize template heading fonts by first occurrence per logical heading level.
3. Run formatting and output a new DOCX.
4. Keep template edits minimal. Only heading font normalization is allowed when requested.

## Commands
Run from repository root (`e:\\vscode\\paiba`):

```powershell
python skills/docx-template-reformatter/scripts/format_docx_report.py --template "template.docx" --input "raw.docx" --output "formatted.docx"
```

Normalize template heading fonts first, then format:

```powershell
python skills/docx-template-reformatter/scripts/format_docx_report.py --template "template.docx" --input "raw.docx" --output "formatted.docx" --normalize-template-headings
```

Optional strict structure matching:

```powershell
--strict-match
```

Optional width unification for all images:

```powershell
--sync-image-width
```

## Behavior Rules
- Treat `--template` as the authoritative page and style source.
- Avoid changing template content except heading run properties when normalization is requested.
- Always create a timestamped template backup before normalization.
- Preserve source image sizes by default to reduce image drift.

## Resources
### scripts/
- `scripts/format_docx_report.py`: one-command entry for optional template heading normalization and report formatting.

### references/
- `references/troubleshooting.md`: common errors and fixes.
