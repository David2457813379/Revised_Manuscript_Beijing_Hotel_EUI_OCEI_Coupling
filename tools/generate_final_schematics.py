from __future__ import annotations

from pathlib import Path
from textwrap import fill

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle


ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "outputs_step1" / "figures"


COLORS = {
    "blue": "#4C78A8",
    "teal": "#008A87",
    "orange": "#F58518",
    "red": "#E45756",
    "purple": "#7B61FF",
    "green": "#54A24B",
    "gray": "#4B5563",
    "light": "#F8FAFC",
    "line": "#1F2937",
}


def _save(fig: plt.Figure, stem: str) -> tuple[Path, Path, Path]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    png = FIG_DIR / f"{stem}.png"
    svg = FIG_DIR / f"{stem}.svg"
    pdf = FIG_DIR / f"{stem}.pdf"
    fig.savefig(png, dpi=360, bbox_inches="tight", facecolor="white")
    fig.savefig(svg, bbox_inches="tight", facecolor="white")
    fig.savefig(pdf, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return png, svg, pdf


def _box(ax, xy, wh, label, fc, ec=None, fs=9, weight="normal", radius=0.02):
    x, y = xy
    w, h = wh
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.012,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec or COLORS["line"],
        linewidth=1.0,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + h / 2,
        label,
        ha="center",
        va="center",
        fontsize=fs,
        fontweight=weight,
        color=COLORS["line"],
        linespacing=1.15,
    )
    return patch


def _arrow(ax, start, end, color=None, lw=1.6, style="-|>", mutation=12, alpha=1.0):
    arr = FancyArrowPatch(
        start,
        end,
        arrowstyle=style,
        mutation_scale=mutation,
        linewidth=lw,
        color=color or COLORS["line"],
        alpha=alpha,
        shrinkA=2,
        shrinkB=2,
    )
    ax.add_patch(arr)
    return arr


def _iso_block(ax, x, y, w, h, dx, dy, face, side, top, edge="#27303A"):
    front = Rectangle((x, y), w, h, facecolor=face, edgecolor=edge, linewidth=1.0)
    side_poly = Polygon(
        [(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)],
        closed=True,
        facecolor=side,
        edgecolor=edge,
        linewidth=1.0,
    )
    top_poly = Polygon(
        [(x, y + h), (x + dx, y + h + dy), (x + w + dx, y + h + dy), (x + w, y + h)],
        closed=True,
        facecolor=top,
        edgecolor=edge,
        linewidth=1.0,
    )
    ax.add_patch(front)
    ax.add_patch(side_poly)
    ax.add_patch(top_poly)
    return front


def generate_hotel_thermal_schematic() -> tuple[Path, Path, Path]:
    fig, ax = plt.subplots(figsize=(13.2, 7.2))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis("off")

    # 3D massing with tower and podium.
    _iso_block(ax, 1.0, 0.8, 6.0, 1.35, 0.85, 0.55, "#D8E7F3", "#B8CEDF", "#E9EEF2")
    _iso_block(ax, 2.0, 2.0, 3.15, 5.8, 0.85, 0.55, "#D8E7F3", "#B8CEDF", "#E9EEF2")
    ax.add_patch(Rectangle((2.02, 7.80), 3.1, 0.1, facecolor="#B91C1C", edgecolor="#27303A", linewidth=0.6))

    for i in range(11):
        for j in range(12):
            ax.add_patch(Rectangle((2.18 + i * 0.25, 2.25 + j * 0.42), 0.16, 0.22, facecolor="#8CB7D8", edgecolor="white", linewidth=0.35))
    for i in range(10):
        ax.add_patch(Rectangle((1.25 + i * 0.55, 1.15), 0.36, 0.30, facecolor="#8CB7D8", edgecolor="white", linewidth=0.4))
    ax.text(3.65, 0.35, "(a) 3D hotel thermal model", fontsize=12, ha="center", fontweight="bold")

    # Engineering annotations.
    ax.text(0.2, 6.8, "Solar gain", fontsize=10, color="#A15C00", ha="left")
    for yy in [6.55, 6.15, 5.75]:
        _arrow(ax, (0.85, yy), (1.95, yy - 0.25), COLORS["orange"], lw=1.4, style="->", mutation=10, alpha=0.9)
    ax.text(0.25, 4.0, "Envelope", fontsize=10, ha="left")
    ax.plot([1.15, 2.0], [4.1, 4.1], color=COLORS["line"], lw=1.0)
    ax.scatter([2.0], [4.1], color=COLORS["line"], s=18)
    ax.text(6.25, 5.75, "Fresh air", fontsize=10, color=COLORS["blue"])
    _arrow(ax, (6.05, 5.6), (5.2, 5.4), COLORS["blue"], lw=1.8)
    ax.text(6.25, 4.2, "HVAC loads", fontsize=10, color=COLORS["red"])
    _arrow(ax, (5.2, 4.35), (6.0, 4.35), COLORS["red"], lw=1.7)
    ax.text(6.25, 3.1, "DHW demand", fontsize=10, color=COLORS["purple"])
    _arrow(ax, (5.05, 3.0), (6.05, 3.0), COLORS["purple"], lw=1.7)
    ax.text(0.25, 2.0, "Internal gains", fontsize=10, color="#7A4B00")
    ax.scatter([1.75], [2.05], color="#7A4B00", s=18)
    ax.plot([0.9, 1.75], [2.05, 2.05], color="#7A4B00", lw=1.0)

    # Typical plan.
    plan_x, plan_y = 8.2, 5.25
    ax.add_patch(Rectangle((plan_x, plan_y), 6.6, 2.15, facecolor="white", edgecolor=COLORS["line"], linewidth=1.0))
    for side_y in [plan_y + 1.25, plan_y + 0.10]:
        for i in range(7):
            ax.add_patch(Rectangle((plan_x + 0.15 + i * 0.72, side_y), 0.64, 0.78, facecolor="#A8C7E8", edgecolor="#5B7FA6", linewidth=0.6))
    ax.add_patch(Rectangle((plan_x + 0.08, plan_y + 0.98), 6.44, 0.35, facecolor="#F6D778", edgecolor="#D8B45A", linewidth=0.6))
    ax.add_patch(Rectangle((plan_x + 5.33, plan_y + 0.10), 1.15, 1.93, facecolor="#F6A6A6", edgecolor="#C85D5D", linewidth=0.7))
    ax.text(plan_x + 3.3, plan_y - 0.35, "(b) typical corridor plan", fontsize=12, ha="center", fontweight="bold")
    legend = [("Guest rooms", "#A8C7E8"), ("Corridor", "#F6D778"), ("Service core", "#F6A6A6")]
    for k, (lab, col) in enumerate(legend):
        ax.add_patch(Rectangle((8.2 + k * 1.85, 4.45), 0.32, 0.22, facecolor=col, edgecolor="#667085", linewidth=0.5))
        ax.text(8.58 + k * 1.85, 4.56, lab, fontsize=9, va="center")

    # Boundary flow panel.
    _box(ax, (8.05, 0.65), (6.95, 3.15), "", "#FFFFFF", "#6B7280", radius=0.04)
    ax.text(11.55, 3.45, "(c) energy/carbon boundary", fontsize=12, ha="center", fontweight="bold")
    inputs = [("Weather\nsolar, air temp.", COLORS["orange"]), ("Building\ngeometry/envelope", COLORS["blue"]), ("Loads\noccupancy, lighting,\nequipment, DHW", COLORS["purple"])]
    outputs = [("EUI\nkWh/(m2.a)", COLORS["teal"]), ("Carrier energy\nelectricity, gas,\nheating, cooling", COLORS["green"]), ("OCEI\nkgCO2e/(m2.a)", COLORS["red"])]
    for i, (lab, col) in enumerate(inputs):
        _box(ax, (8.35, 2.75 - i * 0.75), (1.75, 0.52), lab, "#F8FAFC", col, fs=8.4)
    _box(ax, (10.55, 1.75), (1.60, 0.75), "EnergyPlus\nannual load\nsimulation", "#FFF7ED", COLORS["orange"], fs=9, weight="bold")
    for i, (lab, col) in enumerate(outputs):
        _box(ax, (12.65, 2.75 - i * 0.75), (1.85, 0.52), lab, "#F8FAFC", col, fs=8.4)
    for y in [3.01, 2.26, 1.51]:
        _arrow(ax, (10.1, y), (10.55, 2.12), COLORS["gray"], lw=1.0, alpha=0.65)
        _arrow(ax, (12.15, 2.12), (12.65, y), COLORS["gray"], lw=1.0, alpha=0.65)

    fig.suptitle("Hotel Thermal-Engineering Boundary for Parametric EUI and OCEI Analysis", fontsize=15.5, fontweight="bold", y=0.98)
    return _save(fig, "hotel_thermal_engineering_schematic_controlled")


def generate_research_workflow_schematic() -> tuple[Path, Path, Path]:
    df = pd.read_csv(ROOT / "data" / "step1_simulation_dataset.csv")
    log = pd.read_csv(ROOT / "outputs_step1" / "simulation_log.csv")
    cutoff = pd.read_csv(ROOT / "outputs_step2" / "variable_cutoff_multimodel_summary.csv")
    cv = pd.read_csv(ROOT / "outputs_step2" / "cv_r2_by_variable_count.csv")
    metrics = pd.read_csv(ROOT / "outputs_step3" / "model_metrics.csv")
    rank = pd.read_csv(ROOT / "outputs_step4" / "eui_ocei_rank_shift_summary.csv").iloc[0]
    sens = pd.read_csv(ROOT / "outputs_step4" / "emission_factor_sensitivity.csv")
    base = sens.loc[sens["scenario"].eq("Baseline")].iloc[0]

    valid = len(df)
    success = int(log["success"].sum())
    severe = int(log["has_severe_error"].sum())
    retained = valid / 20000 * 100
    rejected = 100 - retained
    best = metrics.iloc[0]

    fig = plt.figure(figsize=(16, 9))
    gs = fig.add_gridspec(3, 4, height_ratios=[0.25, 1.95, 0.55], hspace=0.18, wspace=0.18)
    title_ax = fig.add_subplot(gs[0, :])
    title_ax.axis("off")
    title_ax.text(0.5, 0.55, "Reproducible Research Workflow for Beijing Hotel EUI-OCEI Coupling", ha="center", va="center", fontsize=18, fontweight="bold", color=COLORS["line"])

    panel_titles = [
        ("1", "Parametric simulation\ndatabase", COLORS["blue"]),
        ("2", "SRC-SHAP variable\nselection", COLORS["teal"]),
        ("3", "Surrogate-model\ncomparison", COLORS["orange"]),
        ("4", "EUI-OCEI carbon\ncoupling", COLORS["gray"]),
    ]
    axes = [fig.add_subplot(gs[1, i]) for i in range(4)]
    for ax, (num, title, col) in zip(axes, panel_titles):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
        _box(ax, (0.02, 0.02), (0.96, 0.96), "", "#FFFFFF", col, radius=0.025)
        ax.text(0.08, 0.93, num, fontsize=15, color="white", ha="center", va="center", fontweight="bold", bbox=dict(boxstyle="circle,pad=0.35", fc=col, ec=col))
        ax.text(0.53, 0.93, title, ha="center", va="center", fontsize=13, fontweight="bold", color=col, linespacing=1.08)

    # Panel 1.
    ax = axes[0]
    items = [
        ("20,000 LHS candidate cases", 0.72),
        ("Rule-based feasibility screening", 0.57),
        (f"{valid:,} valid EnergyPlus simulations", 0.42),
    ]
    for label, y in items:
        _box(ax, (0.14, y), (0.72, 0.09), label, "#EFF6FF", COLORS["blue"], fs=8.4, weight="bold")
    _arrow(ax, (0.50, 0.72), (0.50, 0.66), COLORS["blue"])
    _arrow(ax, (0.50, 0.57), (0.50, 0.51), COLORS["blue"])
    _box(ax, (0.12, 0.25), (0.76, 0.11), f"{retained:.1f}% retained; {rejected:.1f}% rejected\n{success:,} successful runs; {severe} severe errors", "#F8FAFC", "#9CA3AF", fs=8.2)
    _box(ax, (0.12, 0.11), (0.76, 0.09), "Outputs: EUI, site energy, end uses,\nand simulation log", "#F8FAFC", "#9CA3AF", fs=8.0)

    # Panel 2.
    ax = axes[1]
    ax.text(0.10, 0.77, "Evidence stack", fontsize=10.5, fontweight="bold", color=COLORS["teal"])
    for i, lab in enumerate(["VIF collinearity check", "SRC + bootstrap uncertainty", "SHAP nonlinear cross-check", "18-variable cutoff"]):
        _box(ax, (0.11, 0.62 - i * 0.13), (0.78, 0.085), lab, "#ECFDF5", COLORS["teal"], fs=8.6)
    ax_in = ax.inset_axes([0.16, 0.11, 0.70, 0.22])
    for model, grp in cv.groupby("model"):
        if model in {"LinearRegression", "RidgeCV", "RandomForest", "XGBoost"}:
            ax_in.plot(grp["n_vars"], grp["cv_r2_mean"], lw=1.5, label=model)
    ax_in.axvline(18, color="#111827", lw=1.1, ls="--")
    ax_in.set_xlabel("Variables", fontsize=7)
    ax_in.set_ylabel("CV R$^2$", fontsize=7)
    ax_in.tick_params(labelsize=6)
    ax_in.grid(alpha=0.25)

    # Panel 3.
    ax = axes[2]
    model_groups = [
        "Linear regularized models",
        "Polynomial variants",
        "Tree / boosting models",
    ]
    for i, m in enumerate(model_groups):
        _box(ax, (0.14, 0.72 - i * 0.12), (0.72, 0.075), m, "#FFF7ED", COLORS["orange"], fs=8.0)
    best_text = (
        f"Best: {best.model}\n"
        f"R2 = {best.test_r2:.4f}; RMSE = {best.test_rmse:.2f}\n"
        f"MAPE = {best.test_mape*100:.2f}%"
    )
    _box(ax, (0.16, 0.24), (0.68, 0.18), best_text, "#FFFBEB", COLORS["orange"], fs=8.4, weight="bold")
    _box(ax, (0.14, 0.10), (0.72, 0.075), "17 candidate surrogate models evaluated", "#F8FAFC", "#9CA3AF", fs=8.2)

    # Panel 4.
    ax = axes[3]
    _box(ax, (0.11, 0.69), (0.78, 0.16), "Carrier energy\nElectricity, gas,\ndistrict heating, district cooling", "#F8FAFC", "#9CA3AF", fs=8.0)
    _box(ax, (0.18, 0.48), (0.64, 0.13), "OCEI = sum(E_i x EF_i)", "#F8FAFC", COLORS["gray"], fs=10.2, weight="bold")
    _box(ax, (0.11, 0.25), (0.78, 0.13), f"EUI-OCEI Pearson r = {base.eui_ocei_pearson_r:.3f}\nTop-10% overlap = {rank.top10_overlap_ratio*100:.1f}%", "#F8FAFC", COLORS["gray"], fs=8.7, weight="bold")
    _box(ax, (0.11, 0.10), (0.78, 0.10), "Emission-factor sensitivity tests\nranking robustness", "#F8FAFC", "#9CA3AF", fs=8.5)

    # Inter-panel arrows.
    overlay = fig.add_axes([0, 0, 1, 1], zorder=-1)
    overlay.axis("off")
    for x0, x1 in [(0.245, 0.270), (0.492, 0.517), (0.738, 0.764)]:
        _arrow(overlay, (x0, 0.52), (x1, 0.52), COLORS["blue"], lw=2.2, mutation=16)

    bottom = fig.add_subplot(gs[2, :])
    bottom.axis("off")
    _box(bottom, (0.025, 0.12), (0.95, 0.72), "", "#F8FAFC", "#CBD5E1", radius=0.02)
    bottom_items = [
        ("Full-simulation evidence", f"{valid:,} valid EnergyPlus records\nfrom 20,000 LHS candidates"),
        ("Variable-selection evidence", "SRC, bootstrap stability, SHAP,\nand four-model cutoff curves"),
        ("Model evidence", f"{best.model}: test R2 {best.test_r2:.4f}\nMLP retained as neural comparator"),
        ("Carbon-coupling evidence", f"OCEI mean {pd.read_csv(ROOT / 'outputs_step4/ocei_summary_statistics.csv').iloc[0].mean_ocei:.2f} kgCO2e/(m2.a)\nranking shifts quantified"),
    ]
    for i, (head, text) in enumerate(bottom_items):
        x = 0.05 + i * 0.235
        bottom.text(x, 0.64, head, fontsize=10, fontweight="bold", color=COLORS["line"], transform=bottom.transAxes)
        bottom.text(x, 0.32, text, fontsize=8.8, color=COLORS["gray"], transform=bottom.transAxes, linespacing=1.18)

    return _save(fig, "research_workflow_schematic_final")


def generate_final_schematics() -> list[Path]:
    outputs: list[Path] = []
    for paths in [generate_hotel_thermal_schematic(), generate_research_workflow_schematic()]:
        outputs.extend(paths)
    return outputs


if __name__ == "__main__":
    for path in generate_final_schematics():
        print(path)
