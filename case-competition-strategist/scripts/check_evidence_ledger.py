#!/usr/bin/env python3
"""Validate a populated evidence-ledger.md table for completeness and provenance (stdlib only)."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

VALID_TYPES = {
    "CASE FACT",
    "EXTERNAL FACT",
    "ASSUMPTION",
    "ESTIMATE",
    "INFERENCE",
    "RECOMMENDATION",
}
REQUIRED_COLS = (
    "ID",
    "Claim / metric",
    "Value / unit",
    "Type",
    "Source and exact locator / formula",
    "Verification status",
)


def parse_markdown_table(text: str) -> tuple[list[str], list[list[str]]]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 3:
        return [], []
    headers = [cell.strip() for cell in lines[0].strip("|").split("|")]
    rows: list[list[str]] = []
    for ln in lines[2:]:
        cells = [cell.strip() for cell in ln.strip("|").split("|")]
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        rows.append(cells[: len(headers)])
    return headers, rows


def check_ledger(path: Path) -> tuple[list[str], list[str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    headers, rows = parse_markdown_table(text)
    errors: list[str] = []
    warnings: list[str] = []

    if not headers:
        return ["No Markdown table found in evidence ledger."], warnings

    col_index = {h: i for i, h in enumerate(headers)}
    missing_cols = [c for c in REQUIRED_COLS if c not in col_index]
    if missing_cols:
        errors.append(f"Missing required columns: {', '.join(missing_cols)}")
        return errors, warnings

    seen_ids: set[str] = set()
    active_rows = 0
    for r_num, row in enumerate(rows, start=1):
        eid = row[col_index["ID"]].strip()
        claim = row[col_index["Claim / metric"]].strip()
        value = row[col_index["Value / unit"]].strip()
        etype = row[col_index["Type"]].strip().upper()
        source = row[col_index["Source and exact locator / formula"]].strip()
        status = row[col_index["Verification status"]].strip().lower()

        # Skip blank template placeholder rows
        if not claim and not value and not source and ("/" in etype or not etype):
            continue

        active_rows += 1
        if not eid:
            errors.append(f"Row {r_num}: missing ID.")
        elif eid in seen_ids:
            errors.append(f"Row {r_num}: duplicate ID '{eid}'.")
        else:
            seen_ids.add(eid)

        if not claim:
            errors.append(f"Row {r_num} ({eid}): missing Claim / metric.")
        if etype not in VALID_TYPES:
            errors.append(
                f"Row {r_num} ({eid}): invalid Type '{etype}'. Expected one of {sorted(VALID_TYPES)}."
            )
        if not source:
            errors.append(f"Row {r_num} ({eid}): missing Source and exact locator / formula.")

        if etype in {"CASE FACT", "EXTERNAL FACT"} and not value:
            warnings.append(f"Row {r_num} ({eid}): {etype} has empty Value / unit.")
        if etype == "EXTERNAL FACT" and "Publication date" in col_index:
            pub_date = row[col_index["Publication date"]].strip()
            if not pub_date:
                warnings.append(f"Row {r_num} ({eid}): EXTERNAL FACT missing Publication date.")
        if status in {"", "pending", "unverified", "unresolved"}:
            warnings.append(f"Row {r_num} ({eid}): verification status is '{status or 'empty'}'.")
        if eid and not re.match(r"^[A-Z]+-\d+[A-Za-z0-9_-]*$", eid):
            warnings.append(f"Row {r_num} ({eid}): ID does not follow pattern like E-01.")

    if active_rows == 0:
        warnings.append("Ledger contains only template placeholder rows (0 active entries).")

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an evidence-ledger.md file.")
    parser.add_argument("ledger", type=Path, help="Path to evidence-ledger.md")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures.")
    args = parser.parse_args()

    if not args.ledger.is_file():
        print(f"ERROR: File not found: {args.ledger}", file=sys.stderr)
        return 2

    errors, warnings = check_ledger(args.ledger)
    print(f"Evidence ledger check: {args.ledger}")
    for msg in errors:
        print(f"ERROR: {msg}")
    for msg in warnings:
        print(f"WARN:  {msg}")
    if errors or (args.strict and warnings):
        print(f"STATUS: FAIL ({len(errors)} errors, {len(warnings)} warnings)")
        return 1
    print(f"STATUS: PASS ({len(warnings)} warnings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
