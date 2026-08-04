from pathlib import Path
import pandas as pd
from affective_reading.modeling import leave_one_text_out

if __name__ == "__main__":
    table = pd.read_csv("results/generated/synthetic_modeling_table.csv")
    output = Path("results/generated/synthetic_loso_metrics.csv")
    leave_one_text_out(table).to_csv(output, index=False)
    print(output)
