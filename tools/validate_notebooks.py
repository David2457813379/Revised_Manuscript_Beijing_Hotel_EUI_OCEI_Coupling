"""Execute notebooks in an isolated validation workspace.

The script copies the notebooks plus input/data folders into
archive/validation_runs/<timestamp>/ and executes the selected notebooks there.
This avoids overwriting the repository's formal outputs during debugging.
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import os
import shutil
from datetime import datetime
from pathlib import Path
from time import perf_counter

import nbformat
from nbclient import NotebookClient


NOTEBOOKS = {
    "01": "01_Parametric_Simulation_Database_Construction.ipynb",
    "02": "02_SRC_Sensitivity_and_Variable_Selection.ipynb",
    "03": "03_ML_Model_Training_and_Evaluation.ipynb",
    "04": "04_EUI_OCEI_Coupling_and_Carbon_Analysis.ipynb",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate EUI-OCEI notebooks in an isolated workspace.")
    parser.add_argument(
        "--notebooks",
        default="all",
        help="Comma-separated notebook ids, for example all, 02,03,04, or 03.",
    )
    parser.add_argument(
        "--samples",
        type=int,
        default=200,
        help="Temporary sample count used for isolated debug validation.",
    )
    parser.add_argument(
        "--full-data",
        action="store_true",
        help="Keep the full copied dataset instead of downsampling data/step1_simulation_dataset.csv.",
    )
    parser.add_argument(
        "--full-step1",
        action="store_true",
        help="Run Notebook 01 with its original EnergyPlus setting. Default patches it to debug mode.",
    )
    parser.add_argument("--timeout", type=int, default=2400, help="Per-notebook timeout in seconds.")
    return parser.parse_args()


def selected_notebooks(value: str) -> list[str]:
    if value.lower() == "all":
        return ["01", "02", "03", "04"]
    out = []
    for item in value.split(","):
        item = item.strip().zfill(2)
        if item not in NOTEBOOKS:
            raise ValueError(f"Unknown notebook id: {item}")
        out.append(item)
    return out


def copy_if_exists(src: Path, dst: Path) -> None:
    if not src.exists():
        return
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True)
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def prepare_workspace(root: Path) -> Path:
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    work = root / "archive" / "validation_runs" / f"validation_{stamp}"
    work.mkdir(parents=True, exist_ok=True)

    for notebook in NOTEBOOKS.values():
        shutil.copy2(root / notebook, work / notebook)
    for folder in ["input", "data", "outputs_step2", "outputs_step3", "tools"]:
        copy_if_exists(root / folder, work / folder)
    return work


def downsample_dataset(work: Path, samples: int) -> None:
    dataset_path = work / "data" / "step1_simulation_dataset.csv"
    if not dataset_path.exists():
        return
    import pandas as pd

    df = pd.read_csv(dataset_path)
    if len(df) <= samples:
        return
    df.sample(n=samples, random_state=42).sort_index().to_csv(dataset_path, index=False, encoding="utf-8-sig")


def patch_step1_debug(nb, samples: int) -> None:
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        source = cell.source or ""
        if '"n_samples": 20000' in source and '"run_energyplus": True' in source:
            source = source.replace('"n_samples": 20000,', f'"n_samples": {samples},')
            source = source.replace('"run_energyplus": True,', '"run_energyplus": False,')
            cell.source = source
            return


@contextlib.contextmanager
def redirect_process_output(log):
    """Redirect Python and native-library stdout/stderr into the validation log."""
    log.flush()
    saved_stdout = os.dup(1)
    saved_stderr = os.dup(2)
    try:
        os.dup2(log.fileno(), 1)
        os.dup2(log.fileno(), 2)
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            yield
    finally:
        log.flush()
        os.dup2(saved_stdout, 1)
        os.dup2(saved_stderr, 2)
        os.close(saved_stdout)
        os.close(saved_stderr)


def execute_notebook(path: Path, work: Path, timeout: int, patch_debug: bool, samples: int, log) -> None:
    nb = nbformat.read(path, as_version=4)
    if patch_debug:
        patch_step1_debug(nb, samples=samples)
    client = NotebookClient(
        nb,
        timeout=timeout,
        kernel_name="python3",
        resources={"metadata": {"path": str(work)}},
    )
    with redirect_process_output(log):
        client.execute()


def main() -> int:
    if hasattr(asyncio, "WindowsSelectorEventLoopPolicy"):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    args = parse_args()
    root = Path.cwd()
    ids = selected_notebooks(args.notebooks)
    work = prepare_workspace(root)
    if not args.full_data:
        downsample_dataset(work, args.samples)
    log_path = work / "validation.log"

    with log_path.open("w", encoding="utf-8") as log:
        log.write(f"Validation workspace: {work}\n")
        log.write(f"Notebook ids: {ids}\n")
        log.write(f"Full data validation: {args.full_data}\n")
        log.write(f"Debug sample count: {args.samples}\n")
        log.flush()

        for notebook_id in ids:
            path = work / NOTEBOOKS[notebook_id]
            start = perf_counter()
            print(f"RUN {NOTEBOOKS[notebook_id]}")
            try:
                execute_notebook(
                    path,
                    work,
                    timeout=args.timeout,
                    patch_debug=(notebook_id == "01" and not args.full_step1),
                    samples=args.samples,
                    log=log,
                )
            except Exception as exc:
                message = f"FAIL {NOTEBOOKS[notebook_id]}: {type(exc).__name__}: {exc}"
                print(message)
                log.write(message + "\n")
                return 1
            elapsed = perf_counter() - start
            message = f"PASS {NOTEBOOKS[notebook_id]} ({elapsed:.1f}s)"
            print(message)
            log.write(message + "\n")
            log.flush()

    print(f"Validation log: {log_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
