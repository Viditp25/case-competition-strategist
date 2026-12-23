#!/usr/bin/env python3
"""Reconcile a draft deliverable against an evidence ledger and basic limits (stdlib only)."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

ID_PATTERN = re.compile(r"\bE-\d+[A-Za-z0-9_-]*\b")
NUM_PATTERN = re.compile(
    r"(?:₹|Rs\.?|USD|\$|EUR|€|£)\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:crore|cr|lakh|lk|million|bn|billion|m|k|mn))?"
    r"|\b\d+(?:\.\d+)?%",
    re.IGNORECASE,
)


def extract_ledger_ids(ledger_path: Path) -> set[str]:
    text = ledger_path.read_text(encoding="utf-8", errors="replace")
    return set(ID_PATTERN.findall(text))


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit deliverable draft vs. evidence ledger.")
    parser.add_argument("deliverable", type=Path, help="Draft Markdown/text file to audit.")
    parser.add_argument("--ledger", type=Path, help="Optional evidence-ledger.md to cross-check IDs.")
    parser.add_argument("--max-words", type=int, help="Optional maximum word count.")
    parser.add_argument("--max-slides", type=int, help="Optional max '## Slide' / '### Slide' headings.")
    args = parser.parse_args()

    if not args.deliverable.is_file():
        print(f"ERROR: File not found: {args.deliverable}", file=sys.stderr)
        return 2

    text = args.deliverable.read_text(encoding="utf-8", errors="replace")
    words = len(text.split())
    slide_headings = re.findall(r"^#{1,3}\s+(?:Slide\s+\d+|\d+\.\s)", text, flags=re.MULTILINE | re.IGNORECASE)
    cited_ids = sorted(set(ID_PATTERN.findall(text)))
    metrics = sorted(set(m.strip() for m in NUM_PATTERN.findall(text)))

    errors: list[str] = []
    warnings: list[str] = []

    print(f"Deliverable audit: {args.deliverable}")
    print(f"- Words: {words}")
    print(f"- Detected slide/section headings: {len(slide_headings)}")
    print(f"- Unique evidence IDs cited: {len(cited_ids)}")
    print(f"- Unique currency/percentage figures found: {len(metrics)}")

    if args.max_words and words > args.max_words:
        errors.append(f"Word count {words} exceeds max limit {args.max_words}.")
    if args.max_slides and len(slide_headings) > args.max_slides:
        errors.append(f"Detected {len(slide_headings)} slides/sections, exceeding max limit {args.max_slides}.")

    if args.ledger:
        if not args.ledger.is_file():
            errors.append(f"Ledger file not found: {args.ledger}")
        else:
            ledger_ids = extract_ledger_ids(args.ledger)
            unknown_ids = sorted(set(cited_ids) - ledger_ids)
            unused_ids = sorted(ledger_ids - set(cited_ids))
            if unknown_ids:
                errors.append(f"IDs cited in draft but missing from ledger: {', '.join(unknown_ids)}")
            if unused_ids:
                warnings.append(f"IDs present in ledger but not cited in draft: {', '.join(unused_ids)}")
    elif not cited_ids and metrics:
        warnings.append("Draft contains figures/percentages but zero evidence IDs (e.g. E-01).")

    if metrics:
        print("- Sample figures to verify consistency:", ", ".join(metrics[:15]))

    for msg in errors:
        print(f"ERROR: {msg}")
    for msg in warnings:
        print(f"WARN:  {msg}")

    if errors:
        print(f"STATUS: FAIL ({len(errors)} errors, {len(warnings)} warnings)")
        return 1
    print(f"STATUS: PASS ({len(warnings)} warnings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
