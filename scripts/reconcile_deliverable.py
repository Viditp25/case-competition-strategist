#!/usr/bin/env python3
"""Reconcile a draft deliverable against an evidence ledger, limits, and deck-polish checks (stdlib only)."""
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
PLACEHOLDER_PATTERN = re.compile(
    r"\b(?:TODO|TBD|LOREM\s+IPSUM|PLACEHOLDER)\b|\[(?:Insert[^\]]*|XX|TBD|TODO)\]",
    re.IGNORECASE,
)
SOURCE_LINE_PATTERN = re.compile(r"Source:\s*([^\n]+)", re.IGNORECASE)
MODERN_SOURCE_PATTERN = re.compile(r"\([a-z0-9.-]+\.[a-z]{2,}\),\s*accessed\s+[A-Z][a-z]{2}\s+\d{4}", re.IGNORECASE)


def extract_ledger_ids(ledger_path: Path) -> set[str]:
    text = ledger_path.read_text(encoding="utf-8", errors="replace")
    return set(ID_PATTERN.findall(text))


def score_action_titles(headings: list[str]) -> tuple[int, int, int]:
    """Return (scored_count, full_sentence_count, quantified_count)."""
    full_sentence = 0
    quantified = 0
    for raw in headings:
        title = re.sub(r"^#{1,3}\s+(?:Slide\s+\d+[:.\s-]*|\d+\.\s*)", "", raw, flags=re.IGNORECASE).strip()
        words = title.split()
        if len(words) >= 5:
            full_sentence += 1
        if re.search(r"\d", title):
            quantified += 1
    return len(headings), full_sentence, quantified


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit deliverable draft vs. evidence ledger and polish gates.")
    parser.add_argument("deliverable", type=Path, help="Draft Markdown/text file to audit.")
    parser.add_argument("--ledger", type=Path, help="Optional evidence-ledger.md to cross-check IDs.")
    parser.add_argument("--max-words", type=int, help="Optional maximum word count.")
    parser.add_argument("--max-slides", type=int, help="Optional max '## Slide' / '### Slide' headings.")
    parser.add_argument("--strict-polish", action="store_true", help="Fail (exit 1) if placeholders or residue terms are found.")
    parser.add_argument("--forbidden-terms", type=str, help="Comma-separated template residue terms to flag (e.g. 'Tesla,GM').")
    args = parser.parse_args()

    if not args.deliverable.is_file():
        print(f"ERROR: File not found: {args.deliverable}", file=sys.stderr)
        return 2

    text = args.deliverable.read_text(encoding="utf-8", errors="replace")
    words = len(text.split())
    slide_headings = re.findall(r"^#{1,3}\s+(?:Slide\s+\d+[^\n]*|\d+\.\s[^\n]*)", text, flags=re.MULTILINE | re.IGNORECASE)
    cited_ids = sorted(set(ID_PATTERN.findall(text)))
    metrics = sorted(set(m.strip() for m in NUM_PATTERN.findall(text)))
    placeholders = sorted(set(m.group(0) for m in PLACEHOLDER_PATTERN.finditer(text)))
    source_lines = [m.group(1).strip() for m in SOURCE_LINE_PATTERN.finditer(text)]
    non_standard_sources = [s for s in source_lines if not MODERN_SOURCE_PATTERN.search(s)]

    errors: list[str] = []
    warnings: list[str] = []

    print(f"Deliverable audit: {args.deliverable}")
    print(f"- Words: {words}")
    print(f"- Detected slide/section headings: {len(slide_headings)}")
    print(f"- Unique evidence IDs cited: {len(cited_ids)}")
    print(f"- Unique currency/percentage figures found: {len(metrics)}")
    print(f"- Source lines found: {len(source_lines)} (matching '<domain>, accessed Mon YYYY': {len(source_lines) - len(non_standard_sources)})")

    if slide_headings:
        total, full_s, quant = score_action_titles(slide_headings)
        print(f"- Action-title check: {full_s}/{total} sentence-length (>=5 words), {quant}/{total} quantified (score {full_s + quant}/{total * 2})")

    if args.max_words and words > args.max_words:
        errors.append(f"Word count {words} exceeds max limit {args.max_words}.")
    if args.max_slides and len(slide_headings) > args.max_slides:
        errors.append(f"Detected {len(slide_headings)} slides/sections, exceeding max limit {args.max_slides}.")

    if placeholders:
        msg = f"Unreplaced placeholder(s) found: {', '.join(placeholders[:10])}"
        (errors if args.strict_polish else warnings).append(msg)

    if non_standard_sources:
        warnings.append(
            f"{len(non_standard_sources)} Source line(s) do not match 'Source: <Publisher> (<domain>), accessed <Mon YYYY>'."
        )

    if args.forbidden_terms:
        terms = [t.strip() for t in args.forbidden_terms.split(",") if t.strip()]
        hits = [t for t in terms if re.search(rf"\b{re.escape(t)}\b", text, flags=re.IGNORECASE)]
        if hits:
            msg = f"Possible copy-paste template residue term(s): {', '.join(hits)}"
            (errors if args.strict_polish else warnings).append(msg)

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
