"""Validate Frappe's headerless src, translation, context resource."""
import csv
import re
from collections import Counter
from pathlib import Path

TOKENS = re.compile(r"</?[A-Za-z][^<>\n]*?>|\{\{[^{}]+\}\}|\{[^{}\n]*\}|%(?:\([^)]+\))?[0-9.]*[sdifr]|\$\w+|https?://[^\s<>]+|\x60[^\x60\n]+\x60")

def compatible(source, target):
    return Counter(TOKENS.findall(source)) == Counter(TOKENS.findall(target))

if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "erpnext_zh_hans/translations/zh.csv"
    seen = set()
    with path.open(encoding="utf-8", newline="") as stream:
        for number, (source, target, context) in enumerate(csv.reader(stream), 1):
            key = source.replace("\\n", "\n") + (":" + context if context else "")
            if not source or not target.strip() or key in seen or not compatible(source, target) or "▁" in target:
                raise SystemExit(f"Invalid translation at row {number}")
            seen.add(key)
    if not seen:
        raise SystemExit("Empty catalog")
    print(f"Validated {len(seen)} unique Frappe translation keys.")
