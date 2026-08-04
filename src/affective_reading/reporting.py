from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def make_coefficient_figure(coefficients: pd.DataFrame, output_path: str | Path) -> Path:
    focal = coefficients[coefficients["term"].isin(["surprisal_z", "surprisal_x_valence", "surprisal_x_arousal"])].copy()
    labels = {
        "surprisal_z": "Surprisal",
        "surprisal_x_valence": "Surprisal × contextual valence",
        "surprisal_x_arousal": "Surprisal × contextual arousal",
    }
    focal["label"] = focal["term"].map(labels)
    focal = focal.reset_index(drop=True)
    y = range(len(focal))
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    ax.errorbar(
        focal["estimate"], y,
        xerr=[focal["estimate"] - focal["ci_lower"], focal["ci_upper"] - focal["estimate"]],
        fmt="o", capsize=4,
    )
    ax.axvline(0, linewidth=1)
    ax.set_yticks(list(y), focal["label"])
    ax.set_xlabel("Synthetic coefficient estimate")
    ax.set_title("Example affect-sensitive surprisal model")
    fig.tight_layout()
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=180)
    plt.close(fig)
    return output
