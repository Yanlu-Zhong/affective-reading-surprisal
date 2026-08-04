from __future__ import annotations

from collections import Counter
import math
from typing import Iterable
import pandas as pd

START = "<s>"
UNK = "<unk>"


def _context(tokens: list[str], index: int, order: int) -> tuple[str, ...]:
    if order <= 1:
        return ()
    left = [START] * (order - 1) + tokens[:index]
    return tuple(left[-(order - 1):])


def _counts(sentences: Iterable[list[str]], order: int) -> tuple[Counter, Counter, set[str]]:
    ngrams: Counter = Counter()
    contexts: Counter = Counter()
    vocab: set[str] = set()
    for sentence in sentences:
        sent = [w.lower() for w in sentence]
        vocab.update(sent)
        for i, word in enumerate(sent):
            ctx = _context(sent, i, order)
            ngrams[(ctx, word)] += 1
            contexts[ctx] += 1
    return ngrams, contexts, vocab


def _probability(word: str, ctx: tuple[str, ...], ngrams: Counter, contexts: Counter, vocab: set[str], alpha: float) -> float:
    vocab_size = max(len(vocab) + 1, 2)
    numerator = ngrams.get((ctx, word), 0) + alpha
    denominator = contexts.get(ctx, 0) + alpha * vocab_size
    return numerator / denominator


def score_sentence_held_out(token_table: pd.DataFrame, order: int = 3, alpha: float = 0.25) -> pd.DataFrame:
    required = ["text_id", "sentence_id", "token_id", "word_id", "word"]
    missing = set(required) - set(token_table.columns)
    if missing:
        raise ValueError(f"token table missing columns: {sorted(missing)}")
    if order < 1:
        raise ValueError("order must be at least 1")

    tokens = token_table[required].drop_duplicates("token_id").sort_values(["text_id", "word_id"])
    sentence_rows = list(tokens.groupby(["text_id", "sentence_id"], sort=False))
    all_sentences = [group["word"].astype(str).str.lower().tolist() for _, group in sentence_rows]
    output = []
    for held_index, ((text_id, sentence_id), group) in enumerate(sentence_rows):
        train = [s for idx, s in enumerate(all_sentences) if idx != held_index]
        ngrams, contexts, vocab = _counts(train, order)
        sentence_tokens = group["word"].astype(str).str.lower().tolist()
        for i, row in enumerate(group.itertuples(index=False)):
            word = sentence_tokens[i] if sentence_tokens[i] in vocab else UNK
            ctx = _context(sentence_tokens, i, order)
            p = max(_probability(word, ctx, ngrams, contexts, vocab, alpha), 1e-12)
            output.append({
                "token_id": row.token_id,
                "sloo_surprisal": -math.log2(p),
                "ngram_order": order,
            })
    return pd.DataFrame(output)
