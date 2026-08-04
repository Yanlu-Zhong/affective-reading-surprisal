from affective_reading.simulation import simulate_reading_data, make_lexicon
from affective_reading.pipeline import build_modeling_table
from affective_reading.modeling import fit_interaction_model, sentence_permutation_test, leave_one_text_out


def _table():
    return build_modeling_table(simulate_reading_data(), make_lexicon())


def test_clustered_model_returns_focal_terms():
    result = fit_interaction_model(_table())
    assert {"surprisal_z", "surprisal_x_valence", "surprisal_x_arousal"} <= set(result["term"])
    assert result["n_participants"].iloc[0] == 18


def test_permutation_and_loso_run():
    table = _table()
    perm = sentence_permutation_test(table, n_permutations=5)
    loso = leave_one_text_out(table)
    assert len(perm) == 2
    assert perm["permutation_p_value"].between(0, 1).all()
    assert set(loso["model"]) == {"baseline", "affect_interactions"}
    assert loso["held_out_text"].nunique() == 4
