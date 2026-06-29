from pathlib import Path
import argparse, pandas as pd
from affective_reading.features import merge_surprisal
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(); parser.add_argument('--sample', action='store_true'); args=parser.parse_args()
df=pd.read_csv(root/'results/tables/context_affect_sample.csv')
sur=pd.read_csv(root/'data/sample/synthetic_surprisal.csv')
out=merge_surprisal(df, sur)
out.to_csv(root/'results/tables/merged_surprisal_sample.csv', index=False, encoding='utf-8-sig')
print(f'Wrote {len(out)} rows')
