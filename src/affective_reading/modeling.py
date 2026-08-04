from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.sandwich_covariance import cov_cluster_2groups

FOCAL_TERMS = ["surprisal_z", "surprisal_x_valence", "surprisal_x_arousal"]
CONTROL_TERMS = ["word_length_z", "text_position_z", "lag_log_rt_z"]
STANDARDIZE_MAP = {
    "sloo_surprisal": "surprisal_z",
    "prev_sentence_valence": "valence_z",
    "prev_sentence_arousal": "arousal_z",
    "word_length": "word_length_z",
    "text_position": "text_position_z",
    "lag_log_rt": "lag_log_rt_z",
}


def _zscore(series: pd.Series) -> pd.Series:
    sd = float(series.std(ddof=0))
    if not np.isfinite(sd) or sd == 0:
        return pd.Series(np.zeros(len(series)), index=series.index)
    return (series.astype(float) - float(series.mean())) / sd


def _add_interactions(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["surprisal_x_valence"] = out["surprisal_z"] * out["valence_z"]
    out["surprisal_x_arousal"] = out["surprisal_z"] * out["arousal_z"]
    return out


def add_design_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize predictors within one analysis table and add interactions."""
    out = df.copy()
    for source, target in STANDARDIZE_MAP.items():
        out[target] = _zscore(out[source])
    return _add_interactions(out)


def _scale_train_test(train: pd.DataFrame, test: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Use training-fold moments for both training and held-out data."""
    train_out = train.copy()
    test_out = test.copy()
    for source, target in STANDARDIZE_MAP.items():
        mean = float(train[source].mean())
        sd = float(train[source].std(ddof=0))
        if not np.isfinite(sd) or sd == 0:
            train_out[target] = 0.0
            test_out[target] = 0.0
        else:
            train_out[target] = (train[source].astype(float) - mean) / sd
            test_out[target] = (test[source].astype(float) - mean) / sd
    return _add_interactions(train_out), _add_interactions(test_out)


def _fit_ols(df: pd.DataFrame, include_interactions: bool = True):
    terms = ["surprisal_z", "valence_z", "arousal_z"] + CONTROL_TERMS
    if include_interactions:
        terms += ["surprisal_x_valence", "surprisal_x_arousal"]
    x = sm.add_constant(df[terms].astype(float), has_constant="add")
    return sm.OLS(df["log_rt"].astype(float), x).fit(), terms


def fit_interaction_model(df: pd.DataFrame) -> pd.DataFrame:
    design = add_design_columns(df).dropna().copy()
    fit, _ = _fit_ols(design, include_interactions=True)
    participant_groups = pd.factorize(design["participant_id"], sort=True)[0]
    token_groups = pd.factorize(design["token_id"], sort=True)[0]
    cov_both, _, _ = cov_cluster_2groups(fit, participant_groups, token_groups)
    se = np.sqrt(np.maximum(np.diag(cov_both), 0))
    coef = fit.params.to_numpy()
    z = np.divide(coef, se, out=np.full_like(coef, np.nan), where=se > 0)
    p = 2 * stats.norm.sf(np.abs(z))
    return pd.DataFrame({
        "term": fit.params.index,
        "estimate": coef,
        "std_error": se,
        "z_value": z,
        "p_value": p,
        "ci_lower": coef - 1.96 * se,
        "ci_upper": coef + 1.96 * se,
        "inference": "two-way cluster: participant + token",
        "n_rows": len(design),
        "n_participants": design["participant_id"].nunique(),
        "n_tokens": design["token_id"].nunique(),
    })


def _token_aggregate_raw(df: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "text_id", "sentence_id", "token_id", "log_rt", "sloo_surprisal",
        "prev_sentence_valence", "prev_sentence_arousal", "word_length",
        "text_position", "lag_log_rt",
    ]
    return (
        df[columns]
        .groupby(["text_id", "sentence_id", "token_id"], as_index=False)
        .mean(numeric_only=True)
    )


def _interaction_estimates(design: pd.DataFrame) -> dict[str, float]:
    fit, _ = _fit_ols(design, include_interactions=True)
    return {
        term: float(fit.params[term])
        for term in ["surprisal_x_valence", "surprisal_x_arousal"]
    }


def sentence_permutation_test(
    df: pd.DataFrame,
    n_permutations: int = 200,
    seed: int = 20260804,
) -> pd.DataFrame:
    if n_permutations < 1:
        raise ValueError("n_permutations must be positive")
    rng = np.random.default_rng(seed)
    token_raw = _token_aggregate_raw(df)
    observed = _interaction_estimates(add_design_columns(token_raw))
    sentence_context = token_raw[
        ["text_id", "sentence_id", "prev_sentence_valence", "prev_sentence_arousal"]
    ].drop_duplicates()
    draws = {term: [] for term in observed}

    for _ in range(n_permutations):
        shuffled_parts = []
        for _, part in sentence_context.groupby("text_id", sort=False):
            values = part[["prev_sentence_valence", "prev_sentence_arousal"]].to_numpy().copy()
            rng.shuffle(values, axis=0)
            shuffled = part[["text_id", "sentence_id"]].copy()
            shuffled[["prev_sentence_valence", "prev_sentence_arousal"]] = values
            shuffled_parts.append(shuffled)
        shuffled_context = pd.concat(shuffled_parts, ignore_index=True)
        perm_raw = token_raw.drop(
            columns=["prev_sentence_valence", "prev_sentence_arousal"]
        ).merge(shuffled_context, on=["text_id", "sentence_id"], how="left")
        estimates = _interaction_estimates(add_design_columns(perm_raw))
        for term, value in estimates.items():
            draws[term].append(value)

    rows = []
    for term, observed_estimate in observed.items():
        draw_array = np.asarray(draws[term])
        p_value = (
            1 + np.sum(np.abs(draw_array) >= abs(observed_estimate))
        ) / (n_permutations + 1)
        rows.append({
            "term": term,
            "observed_estimate": observed_estimate,
            "permutation_p_value": float(p_value),
            "n_permutations": n_permutations,
            "seed": seed,
        })
    return pd.DataFrame(rows)


def _fit_predict(
    train: pd.DataFrame,
    test: pd.DataFrame,
    include_interactions: bool,
) -> np.ndarray:
    fit, terms = _fit_ols(train, include_interactions=include_interactions)
    x = sm.add_constant(test[terms].astype(float), has_constant="add")
    x = x.reindex(columns=fit.params.index, fill_value=0.0)
    return np.asarray(fit.predict(x), dtype=float)


def leave_one_text_out(df: pd.DataFrame) -> pd.DataFrame:
    token_raw = _token_aggregate_raw(df)
    rows = []
    for text_id in sorted(token_raw["text_id"].unique()):
        train_raw = token_raw[token_raw["text_id"] != text_id].copy()
        test_raw = token_raw[token_raw["text_id"] == text_id].copy()
        train, test = _scale_train_test(train_raw, test_raw)
        outcome = test["log_rt"].to_numpy()
        baseline = _fit_predict(train, test, include_interactions=False)
        interactions = _fit_predict(train, test, include_interactions=True)
        for model, prediction in [
            ("baseline", baseline),
            ("affect_interactions", interactions),
        ]:
            rows.append({
                "held_out_text": text_id,
                "model": model,
                "rmse": float(np.sqrt(np.mean((outcome - prediction) ** 2))),
                "mae": float(np.mean(np.abs(outcome - prediction))),
                "n_test_tokens": int(len(test)),
            })
    return pd.DataFrame(rows)
