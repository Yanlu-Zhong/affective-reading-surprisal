# Affective Reading Surprisal

**A publication-safe research portfolio on how contextual affect and language-model expectations jointly relate to human reading behavior.**

This repository presents the computational ideas, validation logic, and reproducible engineering behind an ongoing psycholinguistics/NLP project. It intentionally uses synthetic text and synthetic reading-time observations: manuscript-specific corpora, model identities, sample sizes, coefficients, figures, and conclusions are withheld during peer review.

## Research direction

Language-model surprisal is often used as a computational proxy for processing difficulty. This project asks a more contextual question: **does the relationship between lexical predictability and reading behavior vary with the affective properties of the preceding discourse?** It also examines whether a pattern observed in a limited passage or model setting generalizes across texts, readers, and alternative language-model assumptions.

The project sits at the intersection of:

- computational psycholinguistics and human sentence processing;
- language-model evaluation through behavioral data;
- affective and discourse-sensitive NLP;
- robust statistical inference and out-of-sample validation;
- reproducible research software.

## What is distinctive about the project

1. **Context-sensitive predictors** — affect is computed from prior discourse rather than the target token alone.
2. **Leakage-controlled language modeling** — sentence-held-out n-gram baselines prevent a target sentence from contributing to its own probability estimates.
3. **Local-to-global auditing** — the workflow separates local replication from corpus-level generalization instead of treating them as equivalent.
4. **Cross-model comparison** — a common interface supports externally computed neural surprisal and transparent statistical baselines.
5. **Multilevel inference** — participant and token dependence are handled through clustered uncertainty estimates and aggregation checks.
6. **Robustness beyond p-values** — sentence-level permutation tests, leave-one-text-out prediction, and heterogeneity diagnostics assess stability.
7. **Interpretive discipline** — lexical valence/arousal summaries are treated as properties of linguistic context, not direct measures of a reader's emotional state.

## Public workflow

```text
synthetic reading data
        │
        ├── quality filtering and lagged controls
        ├── previous-context affect aggregation
        ├── sentence-held-out surprisal estimation
        ├── participant × token modeling table
        ├── robust interaction models
        ├── sentence-level permutation tests
        └── leave-one-text-out predictive evaluation
```

## Repository contents

```text
src/affective_reading/       reusable Python package
scripts/                     executable research workflow
data/sample/                 deterministic synthetic fixtures
data/private/                local-only input boundary
results/example/             synthetic example outputs
results/generated/           ignored runtime outputs
tests/                       unit and integration tests
docs/                        research overview and disclosure scope
.github/workflows/            continuous-integration checks
```

## Quick start

```bash
python -m pip install -e ".[dev]"
python scripts/run_demo.py --output-dir results/generated --n-permutations 100
pytest -q
```

Or use the command-line interface:

```bash
affective-reading demo --output-dir results/generated --n-permutations 100
affective-reading validate --input data/sample/synthetic_reading.csv
```

The demo writes a modeling table, coefficient summary, permutation results, leave-one-text-out metrics, and a coefficient figure. All outputs are synthetic and are provided only to demonstrate the analysis architecture.

## Core methodological components

### Previous-context affect

For each target token, the pipeline summarizes valence and arousal over the immediately preceding sentence. Coverage statistics are retained so that affect estimates can be filtered or audited rather than treated as complete by default.

### Sentence-held-out surprisal

The n-gram implementation excludes the complete target sentence from its training counts before scoring that sentence. This design reduces direct train–test leakage and provides a transparent baseline for generalization checks.

### Robust behavioral modeling

Reading time is modeled as a function of surprisal, contextual affect, their interactions, and standard lexical/positional controls. The public implementation reports two-way clustered standard errors by participant and token.

### Generalization diagnostics

The repository includes two complementary checks:

- **sentence-level permutation**, which preserves within-sentence structure while breaking the alignment between affective context and target sentences;
- **leave-one-text-out prediction**, which evaluates whether interaction terms improve performance on unseen texts.

## Disclosure boundary

This is not the anonymous review supplement and not a numerical reproduction package. The public repository excludes:

- the manuscript title, venue, and submission identifier;
- real participant-level observations and exact corpus subsets;
- restricted lexical resources and copyrighted passages;
- exact model checkpoints or manuscript-specific model labels;
- empirical coefficients, inferential decisions, and paper figures;
- scripts whose constants reveal the anonymous study design.

See [`docs/PUBLIC_RELEASE_SCOPE.md`](docs/PUBLIC_RELEASE_SCOPE.md) for details.

## Suggested GitHub description

> Research on how contextual affect and language-model surprisal jointly relate to human reading behavior, with leakage-controlled baselines and robustness audits.

Suggested topics: `psycholinguistics`, `nlp`, `surprisal`, `reading-time`, `language-models`, `affective-computing`, `reproducible-research`, `statistical-modeling`.

## Citation

During peer review, cite this repository as software rather than linking it to an unpublished manuscript. Repository metadata are provided in [`CITATION.cff`](CITATION.cff).

## License

Code is released under the MIT License. Synthetic fixtures are released under CC0; see [`DATA_LICENSE.md`](DATA_LICENSE.md).
