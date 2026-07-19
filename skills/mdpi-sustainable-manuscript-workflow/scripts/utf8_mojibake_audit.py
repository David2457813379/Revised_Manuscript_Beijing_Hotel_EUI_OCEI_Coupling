#!/usr/bin/env python3
"""Read-only UTF-8 and likely-mojibake audit for manuscript workspaces."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

TEXT_SUFFIXES = {".md", ".py", ".ipynb", ".json", ".csv", ".txt", ".yaml", ".yml"}
SKIP_PARTS = {".git", ".docx_work", "__pycache__", ".ipynb_checkpoints"}
MOJIBAKE = re.compile(r"[\u00c3\u00e2][\x80-\xbf]?|\ufffd")


def iter_text_files(root: Path):
    if root.is_file():
        if root.suffix.lower() in TEXT_SUFFIXES:
            yield root
        return
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        yield path


def audit(path: Path, include_questions: bool) -> list[str]:
    findings: list[str] = []
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        return [f"decode-error: byte {exc.start}"]
    if "\ufffd" in text:
        findings.append("replacement-character")
    if MOJIBAKE.search(text):
        findings.append("likely-mojibake")
    if include_questions and "????" in text:
        findings.append("literal-question-run")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="File or workspace directory to inspect")
    parser.add_argument("--include-question-marks", action="store_true", help="Report literal ???? runs for manual inspection")
    parser.add_argument("--strict", action="store_true", help="Return exit code 1 when a finding is detected")
    args = parser.parse_args()

    checked = 0
    flagged = 0
    for path in iter_text_files(args.path):
        checked += 1
        findings = audit(path, args.include_question_marks)
        if findings:
            flagged += 1
            print(f"FLAG {path}: {', '.join(findings)}")
    print(f"Checked {checked} UTF-8 text candidates; flagged {flagged}.")
    if flagged:
        print("No file was modified. Inspect source bytes and rendering context before repairing anything.")
    return 1 if args.strict and flagged else 0


if __name__ == "__main__":
    raise SystemExit(main())
