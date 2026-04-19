"""Evaluation utilities: metrics and plots."""

from __future__ import annotations

from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)


@dataclass
class ModelResults:
    name: str
    precision: float
    recall: float
    f1: float
    roc_auc: float
    pr_auc: float

    def as_row(self) -> dict:
        return {
            "Model": self.name,
            "Precision": round(self.precision, 4),
            "Recall": round(self.recall, 4),
            "F1": round(self.f1, 4),
            "ROC-AUC": round(self.roc_auc, 4),
            "PR-AUC": round(self.pr_auc, 4),
        }


def evaluate_model(name: str, y_true, y_pred, y_score) -> ModelResults:
    """Compute the core metrics for an imbalanced classifier."""
    return ModelResults(
        name=name,
        precision=precision_score(y_true, y_pred, zero_division=0),
        recall=recall_score(y_true, y_pred, zero_division=0),
        f1=f1_score(y_true, y_pred, zero_division=0),
        roc_auc=roc_auc_score(y_true, y_score),
        pr_auc=average_precision_score(y_true, y_score),
    )


def plot_confusion_matrix(y_true, y_pred, title: str, ax=None):
    """Plot a labeled confusion matrix."""
    if ax is None:
        _, ax = plt.subplots(figsize=(4.5, 4))
    cm = confusion_matrix(y_true, y_pred)
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Legit", "Fraud"],
        yticklabels=["Legit", "Fraud"],
        cbar=False,
        ax=ax,
    )
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title(title)
    return ax


def plot_roc_pr_curves(results: dict[str, tuple], ax=None):
    """Plot overlaid ROC and Precision-Recall curves.

    ``results`` maps model name -> (y_true, y_score).
    """
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    # ROC
    for name, (y_true, y_score) in results.items():
        fpr, tpr, _ = roc_curve(y_true, y_score)
        axes[0].plot(fpr, tpr, label=f"{name} (AUC = {roc_auc_score(y_true, y_score):.3f})")
    axes[0].plot([0, 1], [0, 1], "k--", alpha=0.3)
    axes[0].set_xlabel("False Positive Rate")
    axes[0].set_ylabel("True Positive Rate")
    axes[0].set_title("ROC Curves")
    axes[0].legend(loc="lower right")
    axes[0].grid(alpha=0.3)

    # Precision-Recall
    for name, (y_true, y_score) in results.items():
        precision, recall, _ = precision_recall_curve(y_true, y_score)
        ap = average_precision_score(y_true, y_score)
        axes[1].plot(recall, precision, label=f"{name} (AP = {ap:.3f})")
    axes[1].set_xlabel("Recall")
    axes[1].set_ylabel("Precision")
    axes[1].set_title("Precision-Recall Curves")
    axes[1].legend(loc="lower left")
    axes[1].grid(alpha=0.3)

    fig.tight_layout()
    return fig
