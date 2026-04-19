"""Data loading utilities.

The real dataset should live at ``data/creditcard.csv`` (see ``data/README.md``
for download instructions). When that file is missing — e.g. the first time
someone clones the repo and wants to just run the notebook end-to-end — we
fall back to a small synthetic dataset with the same schema so the code still
executes and the plots still render. Results on synthetic data are **not**
meaningful; always rerun with the Kaggle CSV for the real analysis.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


REAL_DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "creditcard.csv"


def load_data(path: Path | str | None = None) -> pd.DataFrame:
    """Load the credit-card fraud dataset if present, else synthetic fallback.

    Parameters
    ----------
    path : Path | str | None
        Optional override for the CSV path. Defaults to ``data/creditcard.csv``
        at the repo root.
    """
    csv_path = Path(path) if path is not None else REAL_DATA_PATH
    if csv_path.exists():
        print(f"Loading real dataset from {csv_path}")
        return pd.read_csv(csv_path)

    print(
        f"Real dataset not found at {csv_path}. "
        "Falling back to synthetic data — see data/README.md to download the real CSV."
    )
    return generate_synthetic_data()


def generate_synthetic_data(
    n_legit: int = 20_000,
    n_fraud: int = 40,
    random_state: int = 42,
) -> pd.DataFrame:
    """Generate a tiny synthetic dataset that mimics the Kaggle schema.

    Creates ``Time``, 28 PCA-like features ``V1..V28``, ``Amount``, and
    ``Class``. The class imbalance roughly matches the real dataset (~0.2%).
    Fraud points are drawn from a shifted Gaussian so models can actually
    learn *something*, but results are only useful for sanity-checking.
    """
    rng = np.random.default_rng(random_state)

    # Legit transactions: roughly standardized PCA-like features.
    legit = rng.standard_normal((n_legit, 28))
    # Fraud transactions: shifted means on a few dimensions.
    fraud = rng.standard_normal((n_fraud, 28))
    shift = np.zeros(28)
    shift[[2, 10, 13, 16]] = [-2.5, -3.0, -4.0, -3.5]
    fraud += shift

    X = np.vstack([legit, fraud])
    y = np.concatenate([np.zeros(n_legit, dtype=int), np.ones(n_fraud, dtype=int)])

    # Shuffle rows
    order = rng.permutation(len(X))
    X, y = X[order], y[order]

    df = pd.DataFrame(X, columns=[f"V{i}" for i in range(1, 29)])
    df.insert(0, "Time", np.arange(len(df)) * 5.0)
    # Amount: log-normal, larger for some frauds
    amount = rng.lognormal(mean=3.0, sigma=1.0, size=len(df))
    amount[y == 1] *= rng.uniform(0.1, 2.0, size=(y == 1).sum())
    df["Amount"] = amount
    df["Class"] = y
    return df
