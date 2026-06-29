import pandas as pd
import statsmodels.formula.api as smf
from sklearn.preprocessing import StandardScaler

def build_modeling_table(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    cols = ['reading_time_ms','word_len','position','lm_surprisal','context_valence','context_arousal']
    use = [c for c in cols if c in out.columns]
    out[[c + '_z' for c in use]] = StandardScaler().fit_transform(out[use].fillna(out[use].mean()))
    return out

def fit_demo_model(df: pd.DataFrame):
    formula = 'reading_time_ms_z ~ lm_surprisal_z + context_valence_z + context_arousal_z + word_len_z + position_z'
    return smf.ols(formula, data=df.dropna()).fit()
