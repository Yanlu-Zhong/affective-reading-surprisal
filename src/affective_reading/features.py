import pandas as pd

def add_context_affect(df: pd.DataFrame, lexicon: pd.DataFrame) -> pd.DataFrame:
    lex = lexicon.set_index('word')
    rows = []
    for _, row in df.iterrows():
        words = str(row.get('context_window','')).split()
        vals = lex.reindex(words)[['valence','arousal','dominance']].dropna()
        d = row.to_dict()
        for col in ['valence','arousal','dominance']:
            d[f'context_{col}'] = vals[col].mean() if len(vals) else 0.0
        rows.append(d)
    return pd.DataFrame(rows)

def merge_surprisal(df: pd.DataFrame, surprisal: pd.DataFrame) -> pd.DataFrame:
    keys = ['text_id','sent_id','token_id','word']
    return df.merge(surprisal[keys + ['lm_surprisal']], on=keys, how='left')
