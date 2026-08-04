# Replace the existing repository contents

This package is structured to replace the contents of the existing `Affective-Reading-Surprisal` repository while preserving its URL, commit history, star count, and repository settings.

## Recommended Git workflow

```bash
git clone https://github.com/Yanlu-Zhong/Affective-Reading-Surprisal.git
cd Affective-Reading-Surprisal

git checkout -b portfolio-refresh

# Remove tracked files from the old public snapshot.
git rm -r .

# Copy the contents of this replacement package into the repository folder.
# Then review the disclosure scan and tests.
python scripts/check_public_release.py
python -m pip install -e ".[dev]"
pytest -q
python scripts/run_demo.py --output-dir results/generated --n-permutations 100

git add .
git commit -m "Refresh public research portfolio"
git push -u origin portfolio-refresh
```

Open a pull request from `portfolio-refresh` into `main`. Merge only after visually checking the README, file tree, and generated outputs.

## Why use a branch

A branch protects the current public repository until the replacement has passed tests and a final disclosure review. It also creates a clear, auditable diff for the refresh.
