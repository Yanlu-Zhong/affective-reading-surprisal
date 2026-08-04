from pathlib import Path
import pandas as pd
from affective_reading.modeling import fit_interaction_model

if __name__ == "__main__":
    table = pd.read_csv("results/generated/synthetic_modeling_table.csv")
    output = Path("results/generated/synthetic_coefficients.csv")
    fit_interaction_model(table).to_csv(output, index=False)
    print(output)
