# Troubleshooting

## Strict Match Failed
- Error example: `paragraph count mismatch`.
- Cause: template and input structures are not one-to-one.
- Fix: remove `--strict-match`, or use a template version with matching section structure.

## Image Position Looks Wrong
- Default behavior keeps source image sizes.
- Do not pass `--sync-image-width` unless all images should be width-normalized.
- Ensure template image paragraphs use expected alignment and spacing.

## Template Font Inconsistency
- Run with `--normalize-template-headings`.
- The script creates a timestamped backup before changing template heading runs.

## File Not Found or Invalid DOCX
- Confirm all input files exist.
- Confirm file extension is `.docx`.
- Avoid temporary lock files (`~$*.docx`).
