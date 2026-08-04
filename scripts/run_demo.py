from __future__ import annotations

import argparse
import json
from affective_reading.workflow import run_demo


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="data/sample/synthetic_reading.csv")
    parser.add_argument("--lexicon", default="data/sample/synthetic_affect_lexicon.csv")
    parser.add_argument("--output-dir", default="results/generated")
    parser.add_argument("--n-permutations", type=int, default=100)
    parser.add_argument("--order", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(run_demo(
        args.reading, args.lexicon, args.output_dir,
        n_permutations=args.n_permutations, order=args.order,
    ), indent=2))


if __name__ == "__main__":
    main()
