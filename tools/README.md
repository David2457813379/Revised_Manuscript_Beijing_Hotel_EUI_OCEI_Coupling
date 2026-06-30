# Optional Quality Tools

The scripts in this folder support quality assurance and local reproducibility. They do not replace the formal four-notebook workflow.

## Static Check

```powershell
python tools/check_repository_quality.py
```

Checks:

- root notebooks are readable
- code cells parse as Python
- each code cell is preceded by separate Chinese and English note cells
- notebook outputs do not store old tracebacks or warnings
- stale placeholders and known old bug patterns are absent

## Isolated Validation

```powershell
python tools/validate_notebooks.py --notebooks 02,03,04
```

This copies notebooks plus required input/output folders into `archive/validation_runs/` and executes them there, so debugging does not overwrite formal outputs.

Validate all notebooks with Notebook 01 forced to debug mode:

```powershell
python tools/validate_notebooks.py --notebooks all --samples 200
```

Run full Notebook 01 only when full EnergyPlus evidence is required:

```powershell
python tools/validate_notebooks.py --notebooks 01 --full-step1
```

Always report which command was run and whether full EnergyPlus was executed.
