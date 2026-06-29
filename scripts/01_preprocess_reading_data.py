from pathlib import Path
import argparse, pandas as pd
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(); parser.add_argument('--sample', action='store_true'); args=parser.parse_args()
df=pd.read_csv(root/'data/sample/synthetic_reading_word_level.csv')
df=df[df['reading_time_ms'].between(100,3000)].copy()
(root/'results/tables').mkdir(parents=True, exist_ok=True)
df.to_csv(root/'results/tables/preprocessed_reading_sample.csv', index=False, encoding='utf-8-sig')
print(f'Wrote {len(df)} rows')
