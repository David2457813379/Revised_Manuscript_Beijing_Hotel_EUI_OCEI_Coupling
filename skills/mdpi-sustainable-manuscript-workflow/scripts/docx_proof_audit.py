#!/usr/bin/env python3
"""Read-only structural audit for an MDPI DOCX proof or manuscript."""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
ERROR_TEXT = "Error! Reference source not found."


def read_xml(archive: zipfile.ZipFile, name: str) -> ET.Element | None:
    try:
        return ET.fromstring(archive.read(name))
    except KeyError:
        return None


def count(root: ET.Element | None, tag: str) -> int:
    return 0 if root is None else len(root.findall(f".//{tag}"))


def all_xml_text(archive: zipfile.ZipFile) -> str:
    parts: list[str] = []
    for name in archive.namelist():
        if name.startswith("word/") and name.endswith(".xml"):
            try:
                parts.append(archive.read(name).decode("utf-8", errors="replace"))
            except KeyError:
                pass
    return "\n".join(parts)


def audit(path: Path) -> dict[str, object]:
    with zipfile.ZipFile(path) as archive:
        document = read_xml(archive, "word/document.xml")
        comments = read_xml(archive, "word/comments.xml")
        xml_text = all_xml_text(archive)
        fields = xml_text.count(" REF ") + xml_text.count(" REF\\")
        return {
            "file": str(path),
            "zip_ok": True,
            "comments": count(comments, W + "comment"),
            "tracked_insertions": count(document, W + "ins"),
            "tracked_deletions": count(document, W + "del"),
            "tables": count(document, W + "tbl"),
            "native_math_objects": count(document, M + "oMath") + count(document, M + "oMathPara"),
            "inline_shapes": count(document, "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}inline"),
            "ref_field_signatures": fields,
            "broken_reference_string": ERROR_TEXT in xml_text,
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        result = audit(args.docx)
    except (OSError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f"AUDIT ERROR: {exc}")
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for key, value in result.items():
            print(f"{key}: {value}")
    return 1 if result["broken_reference_string"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
