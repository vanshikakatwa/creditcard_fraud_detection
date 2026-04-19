# Pushing this project to GitHub (beginner-friendly)

Two paths: **Path A** uses VS Code's built-in buttons (recommended for first-timers — no terminal needed). **Path B** is the classic command-line version. Pick one.

---

## Path A — Push from VS Code (easiest)

### 1. Install prerequisites (one-time)

- **Git** — [git-scm.com/download](https://git-scm.com/downloads). Install with defaults.
- **VS Code** — [code.visualstudio.com](https://code.visualstudio.com/). Install with defaults.
- A **GitHub account** — [github.com/signup](https://github.com/signup).

### 2. Open the project in VS Code

- Open VS Code.
- **File → Open Folder…** → select `C:\Users\Vanshika\Desktop\cc project`.
- When VS Code pops a "Do you trust the authors?" dialog, click **Yes, I trust the authors**.
- A notification will say "This workspace has extension recommendations." Click **Install** — you'll get the Python and Jupyter extensions, which you'll need to run the notebook.

### 3. Tell Git who you are (one-time)

- In VS Code, open the terminal: **Terminal → New Terminal** (or press `` Ctrl+` ``).
- Paste these two lines:

```bash
git config --global user.name "Vanshika"
git config --global user.email "vanshikakatwa@gmail.com"
```

### 4. Initialize the repo and make the first commit

- Click the **Source Control** icon on the left sidebar (looks like a branching line — third icon from top).
- You'll see a button **"Initialize Repository"**. Click it.
- All the project files will appear under "Changes". In the message box at the top of the Source Control panel, type: `Initial commit: credit card fraud detection project`.
- Click **Commit**. It will ask "Would you like to stage all your changes and commit them directly?" — click **Yes**.

### 5. Publish to GitHub (one click)

- After the commit, the Source Control panel will show a button **"Publish Branch"** (or **"Publish to GitHub"**).
- Click it.
- VS Code will open a GitHub sign-in flow in your browser. Authorize it — this links VS Code to your GitHub account.
- Back in VS Code, a dropdown will ask whether to publish as a **public** or **private** repo. Choose **public repository** (so recruiters can see it). The repo name will default to `cc project` — change it to `credit-card-fraud-detection` (better name for your resume).
- Done. VS Code will show a notification with a link to the new repo on github.com.

### 6. Everyday workflow in VS Code

Whenever you change a file:

1. Type a short message in the Source Control message box describing what you did.
2. Click the ✔ **Commit** button (stages + commits in one step if nothing is staged).
3. Click the **Sync Changes** button (little circular arrows, top of Source Control panel) to push to GitHub.

---

## Path B — Push from the command line (if you prefer terminal)

### 0. Tell Git who you are (one-time)

```bash
git config --global user.name "Vanshika"
git config --global user.email "vanshikakatwa@gmail.com"
```

### 1. Create an empty repo on GitHub

1. Go to [github.com/new](https://github.com/new).
2. **Name:** `credit-card-fraud-detection`
3. **Public**.
4. **Do NOT** check "Add a README", "Add .gitignore", or "Choose a license" — you already have those.
5. Click **Create repository**.

### 2. Initialize locally and commit

```bash
cd "C:\Users\Vanshika\Desktop\cc project"
git init
git branch -M main
git add .
git commit -m "Initial commit: credit card fraud detection project"
```

### 3. Connect to GitHub and push

Copy the HTTPS URL from the GitHub setup page, then:

```bash
git remote add origin https://github.com/<your-username>/credit-card-fraud-detection.git
git push -u origin main
```

When prompted for a password, use a **Personal Access Token** instead of your actual GitHub password. Create one at [github.com/settings/tokens](https://github.com/settings/tokens) → **Generate new token (classic)** → check the `repo` scope → copy the token and paste it when prompted.

### 4. Everyday workflow

```bash
git status                      # see what changed
git add .                       # stage everything
git commit -m "Describe change" # save a snapshot
git push                        # send to GitHub
```

---

## After pushing — make the repo shine for recruiters

1. Refresh your GitHub repo page. Verify the README renders and `fraud_detection_analysis.ipynb` loads (GitHub renders notebooks in the browser).
2. On the repo page, click the gear icon next to **About** (right sidebar) and add:
   - Description: `End-to-end ML pipeline for detecting fraudulent credit card transactions on a highly imbalanced dataset.`
   - Website: leave blank for now, or add a deployed demo later.
   - Topics: `machine-learning`, `fraud-detection`, `imbalanced-data`, `xgboost`, `scikit-learn`, `python`, `data-science`, `jupyter-notebook`.
3. **Pin the repo** to your GitHub profile: click your avatar → *Your profile* → *Customize your pins* → tick the repo.
4. Add the link to your resume and LinkedIn.
5. **After you run the notebook on the real Kaggle data:** fill in the Results table in `README.md` with your actual metrics, and save the ROC/PR plot as an image under `reports/figures/`. Reference it in the README with:

```markdown
![ROC & PR curves](reports/figures/roc_pr.png)
```

This is the single biggest thing you can do to make the repo impressive — recruiters love to see real numbers.

---

## Running the notebook

Once the repo is pushed, whenever you want to re-run the analysis:

1. Download the Kaggle dataset per `data/README.md` and drop `creditcard.csv` into the `data/` folder.
2. In VS Code's terminal:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
```

3. Open `notebooks/fraud_detection_analysis.ipynb`. VS Code will ask which Python interpreter to use — pick the one inside `.venv`. Then click **Run All** at the top of the notebook.

---

## Troubleshooting

- **VS Code can't find Git** — install Git from [git-scm.com/downloads](https://git-scm.com/downloads), then restart VS Code.
- **"Publish Branch" button is missing** — you haven't committed yet. Make sure the message box has text and you clicked **Commit** first.
- **`fatal: remote origin already exists`** — CLI only. Fix with `git remote set-url origin <new-url>`.
- **Push rejected with "fetch first"** — GitHub has commits you don't. Run `git pull --rebase origin main` first, then push.
- **Long line-ending warnings on Windows** — harmless; they just tell you that Git is converting LF to CRLF. You can silence with `git config --global core.autocrlf true`.
