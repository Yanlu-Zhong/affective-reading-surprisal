# Research overview

## Central problem

Surprisal links probabilistic language models to human processing behavior: less expected words are often associated with longer reading times. However, this relationship may depend on discourse context. The current project studies whether affective properties of preceding language systematically alter the strength of the surprisal–reading-time relationship.

## Research questions

1. Do contextual valence and arousal moderate the behavioral effect of lexical surprisal?
2. Does a locally observed interaction persist across a broader corpus and alternative surprisal models?
3. Are conclusions stable across readers, tokens, sentences, and texts?
4. Do affect-sensitive interactions improve prediction on unseen texts, rather than only in-sample fit?

## Methodological strategy

The project combines participant-by-token reading observations with token-level surprisal and discourse-level affect summaries. It emphasizes four forms of separation:

- **target versus context**: affect is measured in preceding discourse;
- **training versus scoring**: held-out sentences do not train their own n-gram predictor;
- **local versus corpus-wide evidence**: replication and generalization are evaluated separately;
- **explanation versus prediction**: coefficient inference is complemented by held-out evaluation.

## Skills represented

- construction and validation of large participant-token tables;
- alignment of behavioral, lexical, contextual, and model-derived features;
- implementation of leakage-controlled language-model baselines;
- clustered and permutation-based inference;
- text-level cross-validation;
- reproducibility checks, tests, CLI design, and CI automation.

## Interpretation boundary

Valence and arousal features summarize lexical properties of context. They do not establish that participants experienced a specific emotion, and interaction estimates do not by themselves identify a cognitive mechanism. The research is therefore framed as an audit of context sensitivity and generalization rather than as direct measurement of emotion.
