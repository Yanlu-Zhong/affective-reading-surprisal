# Methods map

| Research requirement | Public implementation |
|---|---|
| Participant-token quality control | `preprocessing.prepare_reading_data` |
| Previous-discourse affect | `affect.add_previous_sentence_affect` |
| Coverage auditing | `affect_coverage` and validation checks |
| Leakage-controlled surprisal | `ngram.score_sentence_held_out` |
| Modeling-table assembly | `pipeline.build_modeling_table` |
| Two-way clustered inference | `modeling.fit_interaction_model` |
| Sentence-level randomization | `modeling.sentence_permutation_test` |
| Text-level generalization | `modeling.leave_one_text_out` |
| End-to-end reproducibility | `scripts/run_demo.py` and CI |

The public functions are intentionally general. Manuscript-specific covariate sets, filtering thresholds, model labels, and outcome definitions are not encoded here.
