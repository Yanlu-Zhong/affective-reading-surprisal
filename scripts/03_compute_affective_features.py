from pathlib import Path
import argparse, pandas as pd
from affective_reading.features import add_context_affect
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(); parser.add_argument('--sample', action='store_true'); args=parser.parse_args()
df=pd.read_csv(root/'results/tables/context_windows_sample.csv')
lex=pd.read_csv(root/'data/sample/synthetic_affect_lexicon.csv')
out=add_context_affect(df, lex)
out.to_csv(root/'results/tables/context_affect_sample.csv', index=False, encoding='utf-8-sig')
print(f'Wrote {len(out)} rows')
