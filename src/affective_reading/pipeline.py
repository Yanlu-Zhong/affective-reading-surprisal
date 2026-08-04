from __future__ import annotations

import pandas as pd
from .preprocessing import prepare_reading_data
from .affect import add_previous_sentence_affect
from .ngram import score_sentence_held_out


def build_modeling_table(reading: pd.DataFrame, lexicon: pd.DataFrame, order: int = 3) -> pd.DataFrame:
    prepared = prepare_reading_data(reading)
    with_affect = add_previous_sentence_affect(prepared, lexicon)
    token_table = reading[["text_id", "sentence_id", "token_id", "word_id", "word"]].drop_duplicates("token_id")
    surprisal = score_sentence_held_out(token_table, order=order)
    out = with_affect.merge(surprisal, on="token_id", how="left", validate="many_to_one")
    if out["sloo_surprisal"].isna().any():
        raise RuntimeError("surprisal merge produced missing values")
    return out.sort_values(["participant_id", "text_id", "word_id"]).reset_index(drop=True)
