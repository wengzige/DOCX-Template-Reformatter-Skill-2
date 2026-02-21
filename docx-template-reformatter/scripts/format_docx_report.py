from __future__ import annotations

import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from shutil import copy2

from docx import Document


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Normalize template heading fonts (optional) and format an unformatted DOCX report."
    )
    parser.add_argument("--template", required=True, type=Path, help="Template DOCX path")
    parser.add_argument("--input", required=True, type=Path, help="Unformatted DOCX path")
    parser.add_argument("--output", required=True, type=Path, help="Output DOCX path")
    parser.add_argument(
        "--normalize-template-headings",
        action="store_true",
        help="Normalize same-level heading fonts in template by first occurrence",
    )
    parser.add_argument(
        "--strict-match",
        action="store_true",
        help="Enable strict paragraph-to-paragraph matching",
    )
    parser.add_argument(
        "--sync-image-width",
        action="store_true",
        help="Force all output images to use template first-image width",
    )
    return parser.parse_args()


def validate_docx_path(path: Path, must_exist: bool = True) -> None:
    if must_exist and not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if path.suffix.lower() != ".docx":
        raise ValueError(f"Expected .docx file: {path}")


def repo_root_from_script() -> Path:
    # .../skills/docx-template-reformatter/scripts/<this-file>
    return Path(__file__).resolve().parents[3]


def normalize_template_headings(template_path: Path, repo_root: Path) -> tuple[Path, dict[int, int]]:
    sys.path.insert(0, str(repo_root))
    import docx_reformatter  # noqa: WPS433

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = template_path.with_name(
        f"{template_path.stem}.before_heading_font_fix.{stamp}{template_path.suffix}"
    )
    copy2(template_path, backup_path)

    doc = Document(str(template_path))
    changed = docx_reformatter.normalize_heading_fonts_by_first_occurrence(doc)
    doc.save(str(template_path))
    return backup_path, changed


def run_reformatter(
    repo_root: Path,
    template: Path,
    source: Path,
    output: Path,
    strict_match: bool,
    sync_image_width: bool,
) -> None:
    script_path = repo_root / "docx_reformatter.py"
    if not script_path.exists():
        raise FileNotFoundError(f"Reformatter not found: {script_path}")

    cmd = [
        sys.executable,
        str(script_path),
        "--template",
        str(template),
        "--input",
        str(source),
        "--output",
        str(output),
    ]
    if strict_match:
        cmd.append("--strict-match")
    if sync_image_width:
        cmd.append("--sync-image-width")

    subprocess.run(cmd, check=True)


def main() -> None:
    args = parse_args()
    validate_docx_path(args.template, must_exist=True)
    validate_docx_path(args.input, must_exist=True)
    validate_docx_path(args.output, must_exist=False)

    repo_root = repo_root_from_script()

    if args.normalize_template_headings:
        backup_path, changed = normalize_template_headings(args.template, repo_root)
        print(f"Template backup: {backup_path}")
        print(f"Heading paragraphs normalized by level: {changed}")

    run_reformatter(
        repo_root=repo_root,
        template=args.template,
        source=args.input,
        output=args.output,
        strict_match=args.strict_match,
        sync_image_width=args.sync_image_width,
    )
    print(f"Output generated: {args.output}")


if __name__ == "__main__":
    main()
