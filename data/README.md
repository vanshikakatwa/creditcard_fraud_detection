# Data

The raw dataset is **not** committed to this repo (it's ~150 MB, and Kaggle's terms require acceptance of their rules to download it). Follow the steps below to get it locally.

## Option 1: Download manually from Kaggle (easiest)

1. Create a free account at [kaggle.com](https://www.kaggle.com/).
2. Go to the [Credit Card Fraud Detection dataset page](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).
3. Click **Download** (top right). You'll get `creditcardfraud.zip`.
4. Unzip it and move `creditcard.csv` into this `data/` folder.

Your folder should look like:

```
data/
├── README.md        (this file)
└── creditcard.csv   (the dataset you just downloaded)
```

## Option 2: Download via the Kaggle API (nicer for scripting)

1. Install the Kaggle CLI: `pip install kaggle`.
2. Create an API token at [kaggle.com/settings](https://www.kaggle.com/settings) → "Create New Token" (this downloads `kaggle.json`). Move it to `~/.kaggle/kaggle.json` (or `C:\Users\<you>\.kaggle\kaggle.json` on Windows) and `chmod 600` it on Linux/macOS.
3. From the repo root, run:

```bash
kaggle datasets download -d mlg-ulb/creditcardfraud -p data/ --unzip
```

## Dataset citation

If you use this dataset in a public write-up, the authors ask you to cite:

> Andrea Dal Pozzolo, Olivier Caelen, Reid A. Johnson and Gianluca Bontempi. *Calibrating Probability with Undersampling for Unbalanced Classification.* In Symposium on Computational Intelligence and Data Mining (CIDM), IEEE, 2015.

More references on the Kaggle page.
