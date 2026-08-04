from affective_reading.simulation import simulate_reading_data, make_lexicon
from affective_reading.preprocessing import prepare_reading_data
from affective_reading.affect import add_previous_sentence_affect


def test_previous_sentence_affect_is_joined():
    reading = prepare_reading_data(simulate_reading_data())
    out = add_previous_sentence_affect(reading, make_lexicon())
    assert {"prev_sentence_valence", "prev_sentence_arousal", "affect_coverage"} <= set(out.columns)
    assert out["affect_coverage"].between(0, 1).all()
    assert out.loc[out["sentence_id"] == 1, "affect_coverage"].eq(0).all()
