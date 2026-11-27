# Credit Card Fraud Detection

Machine learning pipeline to detect fraudulent credit card transactions in a highly imbalanced dataset (fraud rate ≈ 0.17%). The project compares baseline and tree-based models, handles class imbalance with SMOTE and class-weighting, and is evaluated on metrics appropriate for imbalanced classification (precision, recall, F1, ROC-AUC, PR-AUC) — not accuracy.

## Why this project

Fraud detection is a real-world, high-stakes problem where the cost of a false negative (missed fraud) is very different from the cost of a false positive (annoying a legitimate customer). Accuracy is meaningless when 99.83% of transactions are legitimate — a model that predicts "not fraud" for everything scores 99.83% accuracy and catches zero fraud. This project demonstrates the right way to think about, model, and evaluate a rare-event classification problem.

## Results

| Model | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---|---|---|---|---|
| Logistic Regression (baseline) | 0.8182 | 0.6429| 0.7200 | 0.9582 | 0.7402 |
| Logistic Regression + SMOTE | 0.0591 | 0.9184 | 0.1110 | 0.9712 | 0.7235 |
| Random Forest + class weights | 0.9610 | 0.7551 | 0.8457 | 0.9572 | 0.8589 |
| XGBoost + scale_pos_weight | 0.8913 | 0.8367 | 0.8632 | 0.9665 | 0.8851 |

*Fill in after running `notebooks/fraud_detection_analysis.ipynb` on the Kaggle dataset.*

## Repository structure

```
credit-card-fraud-detection/
├── README.md                  # You are here
├── requirements.txt           # Python dependencies
├── LICENSE                    # MIT license
├── .gitignore                 # Files Git should ignore
├── data/
│   └── README.md              # How to download the dataset (not committed)
├── notebooks/
│   └── fraud_detection_analysis.ipynb   # Full end-to-end analysis
├── src/
│   ├── __init__.py
│   ├── data_loader.py         # Load / generate data
│   ├── preprocessing.py       # Scaling, splitting, resampling
│   └── evaluation.py          # Metrics, plots, reports
└── reports/
    └── figures/               # Saved plots from the notebook
```

## Dataset

This project uses the [Credit Card Fraud Detection dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) from Kaggle (by the Machine Learning Group at ULB). It contains 284,807 transactions made by European cardholders in September 2013, of which 492 (0.172%) are fraudulent.

Features `V1` through `V28` are the result of a PCA transformation for confidentiality. Only `Time`, `Amount`, and the target `Class` (1 = fraud, 0 = legitimate) are original.

**Download instructions** are in [`data/README.md`](data/README.md). The raw CSV is not committed to the repo (too large, and Kaggle license requires attribution) — see `.gitignore`.

## Getting started

### 1. Clone the repo

```bash
git clone https://github.com/<vanshikakatwa>/credit-card-fraud-detection.git
cd credit-card-fraud-detection
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Download the data

Follow the instructions in [`data/README.md`](data/README.md) to place `creditcard.csv` in the `data/` folder.

### 4. Run the notebook

```bash
jupyter lab notebooks/fraud_detection_analysis.ipynb
```

## Methodology

1. **Exploratory Data Analysis** — class distribution, transaction amount by class, temporal patterns, feature correlations.
2. **Preprocessing** — scale `Amount` and `Time` (the PCA features are already standardized), stratified train/test split.
3. **Handling class imbalance** — three strategies compared:
   - SMOTE (synthetic minority oversampling) applied to training data only
   - Class weights passed to the model
   - Combination approaches
4. **Modeling** — Logistic Regression as a baseline, then Random Forest and XGBoost.
5. **Evaluation** — precision, recall, F1, ROC-AUC, precision-recall AUC, confusion matrices, and threshold tuning to reflect real business trade-offs.
6. **Feature importance** — tree-based feature importance and permutation importance on the best model.

## Key takeaways

XGBoost with scale_pos_weight performed best, with a PR-AUC of 0.885 and an F1 of 0.863. On the test set it caught 82 of 98 fraudulent transactions while wrongly flagging only 10 legitimate ones. Logistic Regression with SMOTE reached the highest recall (0.918) but very low precision (0.059), flagging roughly 1,500 transactions to catch 90 frauds, which would block far too many genuine customers in practice. All models scored above 0.95 on ROC-AUC, which shows why PR-AUC is the more useful metric on heavily imbalanced data.

## Tech stack

Python 3.10+, pandas, NumPy, scikit-learn, imbalanced-learn, XGBoost, matplotlib, seaborn, Jupyter.

## License

MIT — see [LICENSE](LICENSE).

## Author

Vanshika — [GitHub](https://github.com/<vanshikakatwa>) · [Email](mailto:vanshikakatwa@gmail.com)
