from pathlib import Path
import pandas as pd
from affective_reading.pipeline import build_modeling_table

if __name__ == "__main__":
    reading = pd.read_csv("data/sample/synthetic_reading.csv")
    lexicon = pd.read_csv("data/sample/synthetic_affect_lexicon.csv")
    output = Path("results/generated/synthetic_modeling_table.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    build_modeling_table(reading, lexicon).to_csv(output, index=False)
    print(output)
