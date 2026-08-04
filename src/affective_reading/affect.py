from __future__ import annotations

import numpy as np
import pandas as pd
from .validation import validate_lexicon


def _token_metadata(reading: pd.DataFrame) -> pd.DataFrame:
    cols = ["text_id", "sentence_id", "token_id", "word_id", "word_in_sentence", "word"]
    return reading[cols].drop_duplicates("token_id").sort_values(["text_id", "word_id"])


def add_previous_sentence_affect(reading: pd.DataFrame, lexicon: pd.DataFrame) -> pd.DataFrame:
    validate_lexicon(lexicon)
    tokens = _token_metadata(reading)
    tokens["norm_word"] = tokens["word"].astype(str).str.lower()
    lex = lexicon.copy().rename(columns={"word": "norm_word"})
    lex["norm_word"] = lex["norm_word"].astype(str).str.lower()
    token_scores = tokens.merge(lex, how="left", on="norm_word", validate="many_to_one")

    sentence = token_scores.groupby(["text_id", "sentence_id"], as_index=False).agg(
        sentence_valence=("valence", "mean"),
        sentence_arousal=("arousal", "mean"),
        matched=("valence", lambda s: int(s.notna().sum())),
        eligible=("token_id", "size"),
    )
    sentence["affect_coverage"] = sentence["matched"] / sentence["eligible"].clip(lower=1)
    sentence["sentence_id"] = sentence["sentence_id"] + 1
    sentence = sentence.rename(columns={
        "sentence_valence": "prev_sentence_valence",
        "sentence_arousal": "prev_sentence_arousal",
    })

    out = reading.merge(
        sentence[["text_id", "sentence_id", "prev_sentence_valence", "prev_sentence_arousal", "affect_coverage"]],
        on=["text_id", "sentence_id"], how="left",
    )
    out["prev_sentence_valence"] = out["prev_sentence_valence"].fillna(0.0)
    out["prev_sentence_arousal"] = out["prev_sentence_arousal"].fillna(0.0)
    out["affect_coverage"] = out["affect_coverage"].fillna(0.0)
    return out
