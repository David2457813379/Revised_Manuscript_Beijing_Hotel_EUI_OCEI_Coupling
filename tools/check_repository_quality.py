"""Static quality checks for the EUI-OCEI notebook package."""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

import nbformat


NOTEBOOKS = [
    Path("01_Parametric_Simulation_Database_Construction.ipynb"),
    Path("02_SRC_Sensitivity_and_Variable_Selection.ipynb"),
    Path("03_ML_Model_Training_and_Evaluation.ipynb"),
    Path("04_EUI_OCEI_Coupling_and_Carbon_Analysis.ipynb"),
]

CHINESE_NOTE_MARKER = "<!-- chinese-cell-note -->"
ENGLISH_NOTE_MARKER = "<!-- english-cell-note -->"
REPLACEMENT_CHAR = chr(0xFFFD)
MOJIBAKE_PATTERNS = ["����", "��", "Ã", "Â"]
BAD_TEXT = ["????", REPLACEMENT_CHAR, "Cell 08 ?", "Cell 04 ?", *MOJIBAKE_PATTERNS]
STALE_OUTPUT_TEXT = [
    "Traceback",
    "ValueError",
    "KeyError",
    "TqdmWarning",
    "IProgress not found",
    "????",
    REPLACEMENT_CHAR,
]
OLD_NB03_PATTERNS = [
    "for model_name, (_, fitted_obj) in fitted_models.items()",
    "fitted_models[name][1]",
]


def check_notebook(path: Path) -> list[str]:
    failures: list[str] = []
    if not path.exists():
        return [f"{path}: missing notebook"]

    nb = nbformat.read(path, as_version=4)
    for index, cell in enumerate(nb.cells):
        source = cell.source or ""
        for marker in BAD_TEXT:
            if marker in source:
                failures.append(f"{path}: cell {index} contains stale placeholder text {marker!r}")

        if cell.cell_type == "code":
            prev_1 = nb.cells[index - 1].source or "" if index >= 1 else ""
            prev_2 = nb.cells[index - 2].source or "" if index >= 2 else ""
            has_bilingual_notes = CHINESE_NOTE_MARKER in prev_2 and ENGLISH_NOTE_MARKER in prev_1
            has_english_only_note = ENGLISH_NOTE_MARKER in prev_1
            if not (has_bilingual_notes or has_english_only_note):
                failures.append(
                    f"{path}: code cell {index} must be preceded by an English note cell; "
                    "local bilingual notebooks may also include a separate Chinese note cell"
                )
            try:
                ast.parse(source)
            except SyntaxError as exc:
                failures.append(f"{path}: code cell {index} has syntax error: {exc}")

            for pattern in OLD_NB03_PATTERNS:
                if pattern in source:
                    failures.append(f"{path}: code cell {index} contains obsolete NB03 fitted_models access")

            outputs = json.dumps(cell.get("outputs", []), ensure_ascii=False)
            if any(token in outputs for token in STALE_OUTPUT_TEXT):
                failures.append(f"{path}: code cell {index} stores stale warning/error output")
            if any(token in outputs for token in MOJIBAKE_PATTERNS):
                failures.append(f"{path}: code cell {index} stores mojibake output")

    return failures


def check_generated_outputs() -> list[str]:
    failures: list[str] = []
    for root in [Path("outputs_step1"), Path("outputs_step2"), Path("outputs_step3"), Path("outputs_step4")]:
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if path.suffix.lower() not in {".csv", ".svg", ".txt", ".json", ".md"}:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            if "????" in text or REPLACEMENT_CHAR in text:
                failures.append(f"{path}: generated text output contains placeholder or replacement characters")
    return failures


def main() -> int:
    failures: list[str] = []
    for notebook in NOTEBOOKS:
        failures.extend(check_notebook(notebook))
    failures.extend(check_generated_outputs())

    if failures:
        print("Repository quality check failed:")
        for item in failures:
            print(f"- {item}")
        return 1

    print("Repository quality check passed.")
    print("- Notebook JSON is readable.")
    print("- Code cells have required explanatory note cells.")
    print("- Local bilingual and reviewer-facing English-only notebook variants are both supported.")
    print("- Code cells parse successfully.")
    print("- Stale warning/error outputs and mojibake artifacts were not found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
