"""Shared sensitivity-analysis helpers for the EUI-OCEI notebooks."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler


def run_src_model(
    df_in: pd.DataFrame,
    feature_list: Sequence[str],
    target: str,
    seed: int = 42,
    B: int = 1000,
) -> pd.DataFrame:
    """Fit standardized regression coefficients with bootstrap uncertainty."""
    missing = [feature for feature in feature_list if feature not in df_in.columns]
    if missing:
        raise KeyError(f"Missing SRC feature columns: {missing}")
    if target not in df_in.columns:
        raise KeyError(f"Missing SRC target column: {target}")

    work = df_in[list(feature_list) + [target]].copy().replace([np.inf, -np.inf], np.nan)
    work[target] = pd.to_numeric(work[target], errors="coerce")
    work = work.dropna(subset=[target]).reset_index(drop=True)
    if len(work) < 10:
        raise ValueError(f"Fewer than 10 valid cases remain for SRC target {target}.")

    X = work[list(feature_list)].apply(pd.to_numeric, errors="coerce")
    X = X.fillna(X.median(numeric_only=True))
    y = work[target].copy()

    X_std = StandardScaler().fit_transform(X)
    y_std = StandardScaler().fit_transform(y.to_numpy().reshape(-1, 1)).ravel()

    model = LinearRegression()
    model.fit(X_std, y_std)
    coef_full = model.coef_

    rng = np.random.default_rng(seed)
    coef_boot = np.zeros((B, X.shape[1]))
    for b in range(B):
        idx = rng.integers(0, len(X), len(X))
        Xb = X.iloc[idx].reset_index(drop=True)
        yb = y.iloc[idx].reset_index(drop=True)

        Xb_std = StandardScaler().fit_transform(Xb)
        yb_std = StandardScaler().fit_transform(yb.to_numpy().reshape(-1, 1)).ravel()

        mb = LinearRegression()
        mb.fit(Xb_std, yb_std)
        coef_boot[b, :] = mb.coef_

    out = pd.DataFrame({
        "feature": list(feature_list),
        "SRC": coef_full,
        "abs_SRC": np.abs(coef_full),
        "CI_low": np.quantile(coef_boot, 0.025, axis=0),
        "CI_high": np.quantile(coef_boot, 0.975, axis=0),
    })
    out["sign_stable"] = (out["CI_low"] > 0) | (out["CI_high"] < 0)
    return out.sort_values("abs_SRC", ascending=False).reset_index(drop=True)
