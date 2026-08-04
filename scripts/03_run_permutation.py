from pathlib import Path
import pandas as pd
from affective_reading.modeling import sentence_permutation_test

if __name__ == "__main__":
    table = pd.read_csv("results/generated/synthetic_modeling_table.csv")
    output = Path("results/generated/synthetic_permutation_results.csv")
    sentence_permutation_test(table, n_permutations=100).to_csv(output, index=False)
    print(output)
