from __future__ import annotations

from pathlib import Path
import json
import pandas as pd
from .pipeline import build_modeling_table
from .modeling import fit_interaction_model, sentence_permutation_test, leave_one_text_out
from .reporting import make_coefficient_figure
from .validation import validate_reading_data, validate_lexicon


def run_demo(
    reading_path: str | Path,
    lexicon_path: str | Path,
    output_dir: str | Path,
    n_permutations: int = 100,
    order: int = 3,
) -> dict[str, str]:
    reading = pd.read_csv(reading_path)
    lexicon = pd.read_csv(lexicon_path)
    summary = validate_reading_data(reading)
    summary.update(validate_lexicon(lexicon))

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    modeling = build_modeling_table(reading, lexicon, order=order)
    coefficients = fit_interaction_model(modeling)
    permutation = sentence_permutation_test(modeling, n_permutations=n_permutations)
    loso = leave_one_text_out(modeling)

    paths = {
        "modeling_table": output / "synthetic_modeling_table.csv",
        "coefficients": output / "synthetic_coefficients.csv",
        "permutation": output / "synthetic_permutation_results.csv",
        "loso": output / "synthetic_loso_metrics.csv",
        "figure": output / "synthetic_coefficient_figure.png",
        "summary": output / "synthetic_run_summary.json",
    }
    modeling.to_csv(paths["modeling_table"], index=False)
    coefficients.to_csv(paths["coefficients"], index=False)
    permutation.to_csv(paths["permutation"], index=False)
    loso.to_csv(paths["loso"], index=False)
    make_coefficient_figure(coefficients, paths["figure"])
    summary.update({
        "analysis_rows": int(len(modeling)),
        "analysis_tokens": int(modeling["token_id"].nunique()),
        "ngram_order": int(order),
        "n_permutations": int(n_permutations),
        "data_status": "synthetic demonstration only",
    })
    paths["summary"].write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return {key: str(path) for key, path in paths.items()}
