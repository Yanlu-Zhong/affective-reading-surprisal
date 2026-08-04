from __future__ import annotations

import argparse
from pathlib import Path
import json
from .simulation import write_sample_data
from .validation import validate_csv
from .workflow import run_demo


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="affective-reading")
    sub = parser.add_subparsers(dest="command", required=True)

    demo = sub.add_parser("demo", help="Run the synthetic end-to-end workflow")
    demo.add_argument("--reading", default="data/sample/synthetic_reading.csv")
    demo.add_argument("--lexicon", default="data/sample/synthetic_affect_lexicon.csv")
    demo.add_argument("--output-dir", default="results/generated")
    demo.add_argument("--n-permutations", type=int, default=100)
    demo.add_argument("--order", type=int, default=3)

    validate = sub.add_parser("validate", help="Validate a reading-data CSV")
    validate.add_argument("--input", required=True)

    generate = sub.add_parser("generate-sample", help="Regenerate deterministic synthetic fixtures")
    generate.add_argument("--output-dir", default="data/sample")
    return parser


def main() -> None:
    args = _parser().parse_args()
    if args.command == "demo":
        outputs = run_demo(args.reading, args.lexicon, args.output_dir, args.n_permutations, args.order)
        print(json.dumps(outputs, indent=2))
    elif args.command == "validate":
        print(json.dumps(validate_csv(args.input), indent=2))
    elif args.command == "generate-sample":
        reading, lexicon = write_sample_data(args.output_dir)
        print(json.dumps({"reading": str(reading), "lexicon": str(lexicon)}, indent=2))


if __name__ == "__main__":
    main()
