from pathlib import Path
import argparse, pandas as pd
from affective_reading.modeling import build_modeling_table
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(); parser.add_argument('--sample', action='store_true'); args=parser.parse_args()
df=pd.read_csv(root/'results/tables/merged_surprisal_sample.csv')
out=build_modeling_table(df)
out.to_csv(root/'results/tables/modeling_table_sample.csv', index=False, encoding='utf-8-sig')
print(f'Wrote {len(out)} rows')
