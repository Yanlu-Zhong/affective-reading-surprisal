from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".py", ".toml", ".txt", ".yml", ".yaml", ".cff", ".json", ".csv"}
SKIP = {".git", ".venv", "__pycache__", ".pytest_cache", "results/generated"}

# Markers that should not appear in a publication-safe public snapshot.
PATTERNS = {
    "submission identifier": re.compile(r"\b(?:ARR|EACL|ACL|EMNLP|NAACL)[-_ ]?\d{2,}\b", re.I),
    "anonymous-review wording": re.compile(r"anonymous supplement|reviewer\s*#?\d", re.I),
    "private unix path": re.compile(r"/(?:home|Users)/[^\s'\"]+"),
    "private windows path": re.compile(r"[A-Za-z]:\\Users\\[^\s'\"]+"),
    "credential marker": re.compile(r"(?:api[_-]?key|secret[_-]?key|access[_-]?token)\s*[:=]", re.I),
}


def iter_text_files():
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if any(rel == item or rel.startswith(item + "/") for item in SKIP):
            continue
        yield path


def main() -> int:
    findings = []
    for path in iter_text_files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        # The scanner's own regex labels are excluded from content scanning.
        if path.name == Path(__file__).name:
            continue
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                findings.append((path.relative_to(ROOT), label))
    if findings:
        for path, label in findings:
            print(f"FAIL: {path}: {label}")
        return 1
    print("PASS: no configured disclosure markers found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
