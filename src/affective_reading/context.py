import pandas as pd

def build_context_windows(df: pd.DataFrame, window_size: int = 5) -> pd.DataFrame:
    df = df.sort_values(['participant','text_id','sent_id','token_id']).copy()
    contexts = []
    for _, group in df.groupby(['participant','text_id','sent_id']):
        words = group['word'].tolist()
        for i, (_, row) in enumerate(group.iterrows()):
            prev = words[max(0, i-window_size):i]
            contexts.append({**row.to_dict(), 'context_window': ' '.join(prev), 'context_n_tokens': len(prev)})
    return pd.DataFrame(contexts)
