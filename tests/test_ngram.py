from affective_reading.simulation import simulate_reading_data
from affective_reading.ngram import score_sentence_held_out


def test_sentence_held_out_scores_every_token_once():
    reading = simulate_reading_data()
    tokens = reading[["text_id", "sentence_id", "token_id", "word_id", "word"]].drop_duplicates("token_id")
    scored = score_sentence_held_out(tokens, order=3)
    assert len(scored) == len(tokens)
    assert scored["token_id"].is_unique
    assert (scored["sloo_surprisal"] > 0).all()
