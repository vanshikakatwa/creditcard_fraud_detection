"""Preprocessing: scaling and stratified splitting."""

from __future__ import annotations

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler


def scale_features(df: pd.DataFrame) -> pd.DataFrame:
    """Robust-scale ``Amount`` and ``Time``.

    The ``V1..V28`` features are already PCA-standardized in the Kaggle data,
    so we only scale ``Amount`` (heavy-tailed) and ``Time`` (seconds elapsed).
    ``RobustScaler`` is used because ``Amount`` has extreme outliers.
    """
    out = df.copy()
    scaler = RobustScaler()
    out[["Amount", "Time"]] = scaler.fit_transform(out[["Amount", "Time"]])
    return out


def stratified_split(
    df: pd.DataFrame,
    target: str = "Class",
    test_size: float = 0.2,
    random_state: int = 42,
):
    """Stratified train/test split. Returns ``(X_train, X_test, y_train, y_test)``."""
    X = df.drop(columns=[target])
    y = df[target]
    return train_test_split(
        X, y, test_size=test_size, stratify=y, random_state=random_state
    )
