from pathlib import Path
import argparse, pandas as pd
from affective_reading.modeling import fit_demo_model
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(); parser.add_argument('--sample', action='store_true'); args=parser.parse_args()
df=pd.read_csv(root/'results/tables/modeling_table_sample.csv')
model=fit_demo_model(df)
out=pd.DataFrame({'term':model.params.index, 'estimate':model.params.values})
out.to_csv(root/'results/tables/demo_model_coefficients.csv', index=False, encoding='utf-8-sig')
print(out.to_string(index=False))
