# Affective Reading-Time Surprisal Workflow

Public companion workflow for linking **human reading-time data**, **language-model surprisal**, and **contextual affective features** in psycholinguistic model evaluation.

This release is specific about the computational pipeline but does not disclose manuscript-specific dataset choices, model names, exact effect estimates, full result figures, or complete modeling tables. It uses synthetic fixtures and generalized source labels so the workflow can be inspected without exposing the unpublished benchmark design.

## What this repository demonstrates

- Word-level reading-time preprocessing
- Context-window construction
- Contextual affect-feature aggregation
- Language-model surprisal table interface
- Modeling-table construction with lexical, contextual, and token-level controls
- Regression-ready design matrices for human reading behavior
- Synthetic tests for each pipeline stage

## Data boundary

Full raw reading corpora, external affect lexicons, language-model checkpoints, and manuscript-specific outputs are not included. Public files are synthetic fixtures or generalized summaries only.

## Quick start

```bash
python -m pip install -r requirements.txt
python scripts/01_preprocess_reading_data.py --sample
python scripts/02_build_context_windows.py --sample
python scripts/03_compute_affective_features.py --sample
python scripts/04_merge_surprisal_features.py --sample
python scripts/05_build_modeling_table.py --sample
python scripts/06_fit_reading_models.py --sample
pytest
```

## Repository layout

```text
src/affective_reading/   pipeline utilities
data/sample/             synthetic reading, affect, and surprisal fixtures
data/private/            local-only raw data placeholder
scripts/                 runnable workflow steps
results/tables/          synthetic output summaries
docs/                    release scope, data statement, CV summary
```
