# Synthetic data dictionary

## `data/sample/synthetic_reading.csv`

| Column | Description |
|---|---|
| `participant_id` | Synthetic reader identifier |
| `text_id` | Synthetic text identifier |
| `sentence_id` | Sentence identifier within text |
| `token_id` | Globally unique target-token identifier |
| `word_id` | Token position within text |
| `word_in_sentence` | Token position within sentence |
| `word` | Synthetic surface form |
| `reading_time_ms` | Simulated reading time |
| `comprehension_ok` | Synthetic quality-control flag |

## `data/sample/synthetic_affect_lexicon.csv`

| Column | Description |
|---|---|
| `word` | Lowercased synthetic lexical item |
| `valence` | Demonstration value on a centered scale |
| `arousal` | Demonstration value on a centered scale |

## Generated analysis columns

| Column | Description |
|---|---|
| `log_rt` | Natural log of reading time |
| `lag_log_rt` | Previous valid reading time for the same participant and text |
| `word_length` | Character length |
| `text_position` | Normalized token position within text |
| `prev_sentence_valence` | Mean lexicon valence in the preceding sentence |
| `prev_sentence_arousal` | Mean lexicon arousal in the preceding sentence |
| `affect_coverage` | Share of eligible preceding-sentence tokens found in the lexicon |
| `sloo_surprisal` | Sentence-held-out n-gram surprisal in bits |
