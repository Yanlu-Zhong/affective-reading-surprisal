from pathlib import Path
import argparse, pandas as pd
from affective_reading.context import build_context_windows
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(); parser.add_argument('--sample', action='store_true'); args=parser.parse_args()
df=pd.read_csv(root/'results/tables/preprocessed_reading_sample.csv')
out=build_context_windows(df)
out.to_csv(root/'results/tables/context_windows_sample.csv', index=False, encoding='utf-8-sig')
print(f'Wrote {len(out)} rows')
