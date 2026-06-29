import pandas as pd
from affective_reading.context import build_context_windows
from affective_reading.features import add_context_affect


def test_context_and_affect_features():
    df = pd.DataFrame([
        {'participant':'P','text_id':'T','sent_id':1,'token_id':1,'word':'quiet','reading_time_ms':200,'word_len':5,'position':1},
        {'participant':'P','text_id':'T','sent_id':1,'token_id':2,'word':'room','reading_time_ms':220,'word_len':4,'position':2},
    ])
    ctx = build_context_windows(df)
    lex = pd.DataFrame([{'word':'quiet','valence':0.2,'arousal':-0.4,'dominance':0.0}])
    out = add_context_affect(ctx, lex)
    assert 'context_valence' in out.columns
