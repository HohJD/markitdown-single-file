#!/usr/bin/env python3
"""Simple MarkItDown runner for PDF and document files."""

import sys
from pathlib import Path

from markitdown import MarkItDown


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 markitdown_agent.py <file-or-folder> [output-folder]")
        sys.exit(1)

    source = Path(sys.argv[1]).expanduser().resolve()
    output_dir = (
        Path(sys.argv[2]).expanduser().resolve()
        if len(sys.argv) > 2
        else Path.cwd() / "markitdown_output"
    )

    if not source.exists():
        print(f"File or folder not found: {source}")
        sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)

    md = MarkItDown()

    if source.is_dir():
        files = sorted(source.rglob('*'))
        targets = [
            p for p in files
            if p.is_file()
            and not any(part.startswith('.') for part in p.relative_to(source).parts)
            and p.suffix.lower() != '.md'
        ]
    else:
        targets = [source]

    for file_path in targets:
        try:
            result = md.convert(str(file_path))
            if source.is_dir():
                rel_path = file_path.relative_to(source).with_suffix('.md')
            else:
                rel_path = Path(f"{file_path.stem}.md")
            out_path = output_dir / rel_path
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(result.markdown, encoding='utf-8')
            print(f"Converted: {file_path} -> {out_path}")
        except Exception as exc:
            print(f"Failed: {file_path} -> {exc}")


if __name__ == "__main__":
    main()
