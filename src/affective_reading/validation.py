from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

READING_REQUIRED = {
    "participant_id", "text_id", "sentence_id", "token_id", "word_id",
    "word_in_sentence", "word", "reading_time_ms", "comprehension_ok",
}
LEXICON_REQUIRED = {"word", "valence", "arousal"}


class ValidationError(ValueError):
    pass


def require_columns(df: pd.DataFrame, required: set[str], name: str) -> None:
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValidationError(f"{name} is missing required columns: {missing}")


def validate_reading_data(df: pd.DataFrame) -> dict[str, int]:
    require_columns(df, READING_REQUIRED, "reading data")
    if df.empty:
        raise ValidationError("reading data is empty")
    if df[["participant_id", "token_id"]].duplicated().any():
        raise ValidationError("participant_id × token_id must be unique")
    if (df["reading_time_ms"] <= 0).any():
        raise ValidationError("reading_time_ms must be positive")
    token_map = df.groupby("token_id")[["text_id", "sentence_id", "word_id", "word"]].nunique()
    if (token_map > 1).any().any():
        raise ValidationError("a token_id maps to inconsistent text metadata")
    return {
        "rows": int(len(df)),
        "participants": int(df["participant_id"].nunique()),
        "tokens": int(df["token_id"].nunique()),
        "texts": int(df["text_id"].nunique()),
        "sentences": int(df[["text_id", "sentence_id"]].drop_duplicates().shape[0]),
    }


def validate_lexicon(df: pd.DataFrame) -> dict[str, int]:
    require_columns(df, LEXICON_REQUIRED, "affect lexicon")
    if df["word"].duplicated().any():
        raise ValidationError("lexicon words must be unique")
    values = df[["valence", "arousal"]].to_numpy(dtype=float)
    if not np.isfinite(values).all():
        raise ValidationError("lexicon scores must be finite")
    return {"entries": int(len(df))}


def validate_csv(path: str | Path) -> dict[str, int]:
    return validate_reading_data(pd.read_csv(path))
