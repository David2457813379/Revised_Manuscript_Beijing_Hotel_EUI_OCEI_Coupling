# Beijing Hotel EUI-OCEI Reproducibility Package

This repository contains the code, data, synchronized outputs, and quality-control tools for the revised manuscript on Energy Use Intensity (EUI) surrogate modelling and Operational Carbon Emission Intensity (OCEI) coupling in Beijing high-rise hotel buildings. The package is organized so that each reviewer-facing claim can be traced to a notebook, input file, output table, figure, or model artifact.

## Reproducible Workflow

Run the four notebooks from the repository root in this order:

1. `01_Parametric_Simulation_Database_Construction.ipynb`
2. `02_SRC_Sensitivity_and_Variable_Selection.ipynb`
3. `03_ML_Model_Training_and_Evaluation.ipynb`
4. `04_EUI_OCEI_Coupling_and_Carbon_Analysis.ipynb`

Each notebook reads documented outputs from the previous step. No hidden notebook state is required.

## Repository Contents

- `input/Beijing.epw`: Beijing weather file used for full EnergyPlus simulation.
- `data/step1_simulation_dataset.csv`: synchronized full-simulation dataset used by Steps 2-4.
- `outputs_step1/`: simulation logs, feasibility-screening diagnostics, measured-EUI benchmark, and Step 1 figures.
- `outputs_step2/`: SRC, VIF, SHAP, variable-cutoff tables, and sensitivity figures.
- `outputs_step3/`: EUI surrogate-model metrics, hyperparameters, selected-feature files, figures, and saved EUI model artifacts.
- `outputs_step4/`: OCEI accounting tables, emission-factor sensitivity, ranking-shift diagnostics, OCEI surrogate metrics, saved OCEI model artifacts, and carbon-coupling figures.
- `tools/`: optional validation utilities for static checks and isolated notebook execution.

Generated raw EnergyPlus run folders are not required for standard reviewer reproduction. The authoritative sample count is defined by `data/step1_simulation_dataset.csv` and `outputs_step1/simulation_log.csv`.

## Environment

Recommended environment:

- Windows 10/11
- Python 3.11
- Jupyter Notebook or JupyterLab
- EnergyPlus 25.2.0
- Python packages: `numpy`, `pandas`, `scipy`, `matplotlib`, `seaborn`, `scikit-learn`, `statsmodels`, `xgboost`, `lightgbm`, `shap`, `joblib`, `nbclient`

Before a full Step 1 rerun, confirm EnergyPlus:

```powershell
C:\EnergyPlusV25-2-0\energyplus.exe --version
```

Start Jupyter from the repository root:

```powershell
jupyter notebook
```

## Step 1: Simulation Database

Notebook: `01_Parametric_Simulation_Database_Construction.ipynb`

Step 1 defines 38 manuscript-aligned hotel parameters, generates `20,000` Latin Hypercube candidate designs, applies input-side physical and functional feasibility screening, generates IDF files, runs EnergyPlus, and benchmarks the simulated EUI distribution against published Beijing hotel measured data.

Key outputs:

- `data/step1_simulation_dataset.csv`
- `outputs_step1/simulation_log.csv`
- `outputs_step1/feasibility_parameter_distribution_shift.csv`
- `outputs_step1/figures/feasibility_screening_analysis.png`
- `outputs_step1/figures/eui_measured_comparison.png`

Synchronized evidence:

- `4,640` feasible and successful EnergyPlus samples.
- `0` severe-error cases in `outputs_step1/simulation_log.csv`.
- Simulated mean EUI is approximately `140.6 kWh/(m2.a)`, compared with the published Beijing hotel measured mean of approximately `123 kWh/(m2.a)`.
- The measured-data comparison is a plausibility and boundary check, not a claim of calibrated real-building prediction.

## Step 2: Sensitivity and Variable Selection

Notebook: `02_SRC_Sensitivity_and_Variable_Selection.ipynb`

Step 2 rebuilds feature engineering from Step 1, checks multicollinearity, estimates standardized regression coefficients (SRC) with bootstrap uncertainty, uses SHAP from an XGBoost surrogate as a nonlinear cross-check, and justifies the 18-variable cutoff through multiple evidence lines.

Key outputs:

- `outputs_step2/src_indices_bootstrap.csv`
- `outputs_step2/src_shap_ranking_comparison.csv`
- `outputs_step2/shap_train_test_rank_stability.csv`
- `outputs_step2/shap_hyperparameter_robustness.csv`
- `outputs_step2/cv_r2_by_variable_count.csv`
- `outputs_step2/variable_cutoff_multimodel_summary.csv`
- `outputs_step2/figures/src_vs_shap_comparison.png`
- `outputs_step2/figures/variable_selection_analysis.png`

Synchronized evidence:

- The 18-variable cutoff is supported by SRC magnitude, bootstrap sign stability, SRC-SHAP agreement, cumulative SRC contribution, and four-model surrogate-fidelity curves.
- `cv_r2_by_variable_count.csv` contains `156` rows: `39` variable counts for each of `LinearRegression`, `RidgeCV`, `RandomForest`, and `XGBoost`.
- The R2 gain beyond 18 variables is small: approximately `0.00085` for LinearRegression, `0.00086` for RidgeCV, `0.00885` for RandomForest, and `0.00438` for XGBoost.
- The cutoff is a parsimonious modelling boundary, not proof that excluded variables are physically irrelevant.

## Step 3: EUI Surrogate Modelling

Notebook: `03_ML_Model_Training_and_Evaluation.ipynb`

Step 3 compares 17 EUI surrogate-model families under a consistent split and cross-validation protocol, records hyperparameters, exports reusable model artifacts, and tests selected-variable models against full-variable variants.

Key outputs:

- `outputs_step3/model_metrics.csv`
- `outputs_step3/model_hyperparameters.csv`
- `outputs_step3/noncore_variable_impact.csv`
- `outputs_step3/top18_variable_features.csv`
- `outputs_step3/models/*.joblib`
- `outputs_step3/figures/model_test_r2.png`
- `outputs_step3/figures/Poly3-RidgeCV_pred_vs_sim_test.png`
- `outputs_step3/figures/mlp_architecture_schematic.png`

Synchronized evidence:

- The leading EUI surrogate is `Poly3-RidgeCV`, with held-out test R2 approximately `0.9976`, RMSE approximately `1.72 kWh/(m2.a)`, and MAPE approximately `1.01%`.
- These metrics quantify fidelity to the deterministic EnergyPlus response surface, not calibrated real-hotel prediction accuracy.
- Non-core-variable tests show that the 18-variable set is a parsimonious and regularized surrogate-modelling basis within the stated simulation boundary.

## Step 4: EUI-OCEI Coupling

Notebook: `04_EUI_OCEI_Coupling_and_Carbon_Analysis.ipynb`

Step 4 maps simulated end-use energy to carbon-accounting carriers, constructs OCEI, tests emission-factor sensitivity, quantifies EUI-OCEI ranking shifts, compares EUI and OCEI sensitivity structures, evaluates OCEI surrogate diagnostics, saves OCEI surrogate model artifacts, and exports a single-design quantitative walkthrough.

Key outputs:

- `outputs_step4/emission_factor_sources.csv`
- `outputs_step4/emission_factor_sensitivity.csv`
- `outputs_step4/ocei_summary_statistics.csv`
- `outputs_step4/carbon_breakdown_by_carrier.csv`
- `outputs_step4/eui_ocei_rank_shift_summary.csv`
- `outputs_step4/eui_ocei_factor_compare_bootstrap_src.csv`
- `outputs_step4/carbon_model_metrics.csv`
- `outputs_step4/models/*_ocei_model.joblib`
- `outputs_step4/quantitative_use_case.csv`
- `outputs_step4/figures/emission_factor_sensitivity.png`
- `outputs_step4/figures/eui_ocei_rank_shift.png`
- `outputs_step4/figures/carbon_contribution_consolidated.png`

Synchronized evidence:

- Baseline mean OCEI is approximately `48.20 kgCO2e/(m2.a)`.
- EUI and OCEI are strongly correlated but not interchangeable; the top-10% EUI/OCEI overlap is approximately `71.8%`.
- Emission-factor sensitivity shows stable ranking structure under electricity-factor and district-cooling COP stress tests, while absolute OCEI changes as expected.
- The single-design walkthrough demonstrates how selected design variables, the EUI surrogate, and the OCEI accounting boundary can be traced for one median-EUI hotel case.

## Full Simulation and Debug Modes

For a full EnergyPlus rerun in Notebook 01:

```python
CONFIG["n_samples"] = 20000
CONFIG["run_energyplus"] = True
```

For fast Python-logic debugging without EnergyPlus:

```python
CONFIG["run_energyplus"] = False
```

Debug mode validates Python logic and downstream data flow only. It must not be cited as full simulation evidence.

## Quality-Assurance Tools

Run the static repository check:

```powershell
python tools/check_repository_quality.py
```

This checks notebook JSON readability, Python syntax, required explanatory note cells, stale warning/error outputs, placeholder artifacts, and known old bug patterns. It supports both the local bilingual notebook convention and the reviewer-facing English-only notebook variant.

Validate downstream notebooks on the synchronized full dataset:

```powershell
python tools/validate_notebooks.py --notebooks 02,03,04 --full-data
```

Run all notebooks in an isolated small-sample debug workspace:

```powershell
python tools/validate_notebooks.py --notebooks all --samples 200
```

Use full Step 1 validation only when a complete EnergyPlus rerun is required:

```powershell
python tools/validate_notebooks.py --notebooks 01 --full-step1
```

Validation outputs are quality-assurance artifacts unless explicitly archived as formal evidence.

## Evidence Boundaries

- The EnergyPlus dataset represents a deterministic simulation response surface under the stated Beijing weather file, hotel parameter ranges, geometry assumptions, HVAC boundary, domestic-hot-water assumptions, and carbon-accounting rules.
- Machine-learning metrics quantify surrogate fidelity to EnergyPlus simulation outputs.
- The measured-EUI benchmark quantifies simulation-to-real scale and boundary differences; it is not empirical calibration.
- OCEI results depend on declared emission factors and carrier-mapping assumptions. Decarbonisation cases are sensitivity or stress-test scenarios unless a specific projection source is cited.
- Manuscript-facing figures use English labels, manuscript-consistent parameter names, readable legends, and checked annotation placement.
## Workflow Skill and Revision History

- Reusable workflow skill: [skills/mdpi-sustainable-manuscript-workflow](skills/mdpi-sustainable-manuscript-workflow/SKILL.md)
- Skill usage guide: [skills/README.md](skills/README.md)
- Chronological repository index: [docs/REVISION_REPOSITORY_INDEX.md](docs/REVISION_REPOSITORY_INDEX.md)

These resources document the manuscript-revision, reviewer-response, reproducibility, production-proof, encoding, and archival workflow without changing the research code or evidence outputs.
