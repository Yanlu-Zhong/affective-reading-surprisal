from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import math
import numpy as np
import pandas as pd


@dataclass(frozen=True)
class SimulationConfig:
    seed: int = 20260804
    n_participants: int = 18


_SENTENCES = [
    ("text_1", 1, "the quiet lantern glowed beside the window"),
    ("text_1", 2, "a cheerful traveler noticed the warm light"),
    ("text_1", 3, "the narrow road continued beyond the garden"),
    ("text_1", 4, "sudden thunder unsettled the patient horse"),
    ("text_2", 1, "a calm musician opened the old wooden case"),
    ("text_2", 2, "the bright melody pleased the waiting crowd"),
    ("text_2", 3, "one difficult passage required careful attention"),
    ("text_2", 4, "the final chord brought gentle relief"),
    ("text_3", 1, "the curious student entered the silent archive"),
    ("text_3", 2, "an alarming note described a distant storm"),
    ("text_3", 3, "several useful records clarified the confusing report"),
    ("text_3", 4, "the encouraging discovery restored steady focus"),
    ("text_4", 1, "a friendly baker prepared bread before sunrise"),
    ("text_4", 2, "the pleasant aroma filled the small kitchen"),
    ("text_4", 3, "a broken timer caused brief concern"),
    ("text_4", 4, "quick teamwork solved the unexpected problem"),
]

_AFFECT = {
    "quiet": (0.20, -0.35), "glowed": (0.35, 0.05), "cheerful": (0.80, 0.45),
    "warm": (0.55, 0.10), "narrow": (-0.10, 0.05), "sudden": (-0.15, 0.70),
    "thunder": (-0.45, 0.85), "unsettled": (-0.70, 0.70), "patient": (0.30, -0.20),
    "calm": (0.50, -0.50), "bright": (0.65, 0.35), "pleased": (0.75, 0.30),
    "difficult": (-0.45, 0.35), "careful": (0.20, 0.05), "gentle": (0.55, -0.30),
    "relief": (0.70, -0.20), "curious": (0.45, 0.30), "silent": (0.00, -0.40),
    "alarming": (-0.75, 0.85), "storm": (-0.55, 0.75), "useful": (0.55, 0.15),
    "clarified": (0.40, 0.00), "confusing": (-0.45, 0.25), "encouraging": (0.75, 0.35),
    "restored": (0.50, -0.10), "steady": (0.30, -0.25), "friendly": (0.70, 0.25),
    "pleasant": (0.70, 0.20), "broken": (-0.55, 0.35), "concern": (-0.50, 0.50),
    "quick": (0.25, 0.40), "teamwork": (0.65, 0.25), "solved": (0.65, 0.20),
    "unexpected": (-0.05, 0.55), "problem": (-0.35, 0.30),
}


def make_lexicon() -> pd.DataFrame:
    return pd.DataFrame(
        [{"word": word, "valence": valence, "arousal": arousal}
         for word, (valence, arousal) in sorted(_AFFECT.items())]
    )


def _token_table() -> pd.DataFrame:
    rows = []
    global_token = 0
    for text_id, sentence_id, sentence in _SENTENCES:
        words = sentence.split()
        for pos, word in enumerate(words, start=1):
            global_token += 1
            rows.append({
                "text_id": text_id,
                "sentence_id": sentence_id,
                "token_id": f"tok_{global_token:03d}",
                "word_in_sentence": pos,
                "word": word,
            })
    tokens = pd.DataFrame(rows)
    tokens["word_id"] = tokens.groupby("text_id").cumcount() + 1
    return tokens


def simulate_reading_data(config: SimulationConfig = SimulationConfig()) -> pd.DataFrame:
    rng = np.random.default_rng(config.seed)
    tokens = _token_table()
    lex = make_lexicon().set_index("word")

    sentence_affect = {}
    for (text_id, sentence_id), group in tokens.groupby(["text_id", "sentence_id"], sort=False):
        vals = [lex.loc[w, "valence"] for w in group["word"] if w in lex.index]
        aros = [lex.loc[w, "arousal"] for w in group["word"] if w in lex.index]
        sentence_affect[(text_id, sentence_id)] = (
            float(np.mean(vals)) if vals else 0.0,
            float(np.mean(aros)) if aros else 0.0,
        )

    word_counts = tokens["word"].value_counts().to_dict()
    rows = []
    participant_offsets = rng.normal(0, 22, config.n_participants)
    for p_idx in range(config.n_participants):
        participant_id = f"reader_{p_idx + 1:02d}"
        for row in tokens.itertuples(index=False):
            prev_aff = sentence_affect.get((row.text_id, row.sentence_id - 1), (0.0, 0.0))
            rarity = -math.log((word_counts[row.word] + 0.5) / (len(tokens) + 0.5 * len(word_counts)))
            base = 220 + participant_offsets[p_idx]
            mean_rt = (
                base
                + 7.0 * len(row.word)
                + 14.0 * rarity
                + 5.0 * row.word_in_sentence
                + 6.0 * rarity * prev_aff[1]
                - 4.0 * rarity * prev_aff[0]
            )
            rt = float(np.clip(rng.normal(mean_rt, 28), 110, 1200))
            comprehension_ok = bool(rng.random() > 0.03)
            rows.append({
                "participant_id": participant_id,
                "text_id": row.text_id,
                "sentence_id": int(row.sentence_id),
                "token_id": row.token_id,
                "word_id": int(row.word_id),
                "word_in_sentence": int(row.word_in_sentence),
                "word": row.word,
                "reading_time_ms": round(rt, 3),
                "comprehension_ok": comprehension_ok,
            })
    return pd.DataFrame(rows)


def write_sample_data(output_dir: str | Path, config: SimulationConfig = SimulationConfig()) -> tuple[Path, Path]:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    reading_path = output / "synthetic_reading.csv"
    lexicon_path = output / "synthetic_affect_lexicon.csv"
    simulate_reading_data(config).to_csv(reading_path, index=False)
    make_lexicon().to_csv(lexicon_path, index=False)
    return reading_path, lexicon_path
