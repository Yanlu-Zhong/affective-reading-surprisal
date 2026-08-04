from __future__ import annotations

import numpy as np
import pandas as pd
from .validation import validate_reading_data


def prepare_reading_data(
    df: pd.DataFrame,
    min_rt: float = 100.0,
    max_rt: float = 3000.0,
) -> pd.DataFrame:
    validate_reading_data(df)
    out = df.copy()
    out = out.loc[out["comprehension_ok"].astype(bool)].copy()
    out = out.loc[out["reading_time_ms"].between(min_rt, max_rt)].copy()
    out["word_length"] = out["word"].astype(str).str.len()
    out["log_rt"] = np.log(out["reading_time_ms"].astype(float))
    out = out.sort_values(["participant_id", "text_id", "word_id"])
    out["lag_log_rt"] = out.groupby(["participant_id", "text_id"], sort=False)["log_rt"].shift(1)
    max_position = out.groupby("text_id")["word_id"].transform("max").clip(lower=1)
    out["text_position"] = out["word_id"] / max_position
    return out.dropna(subset=["lag_log_rt"]).reset_index(drop=True)
