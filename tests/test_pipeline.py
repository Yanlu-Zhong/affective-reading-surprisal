from affective_reading.simulation import simulate_reading_data, make_lexicon
from affective_reading.pipeline import build_modeling_table


def test_modeling_table_contains_core_predictors():
    table = build_modeling_table(simulate_reading_data(), make_lexicon())
    expected = {"log_rt", "lag_log_rt", "prev_sentence_valence", "prev_sentence_arousal", "sloo_surprisal"}
    assert expected <= set(table.columns)
    assert not table[list(expected)].isna().any().any()
