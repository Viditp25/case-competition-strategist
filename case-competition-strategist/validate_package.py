#!/usr/bin/env python3
"""Validate required files, SKILL.md frontmatter, local links, JSON schemas, and SHA-256 manifest."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
REQUIRED = [
    "SKILL.md", "README.md", "ROADMAP.md", "VERSION", "CHANGELOG.md",
    "agents/openai.yaml",
    "scripts/init_case_workspace.py",
    "scripts/check_evidence_ledger.py",
    "scripts/reconcile_deliverable.py",
    "scripts/run_benchmark_batch.py",
    "architecture/README.md", "architecture/component_contracts.md",
    "architecture/module_test_plan.md", "architecture/decisions.md",
    "architecture/schemas/module-envelope.schema.json",
    "architecture/schemas/knowledge-item.schema.json",
    "architecture/schemas/intelligence-pattern.schema.json",
    "architecture/modules/knowledge/README.md",
    "architecture/modules/reasoning/README.md",
    "architecture/modules/intelligence/README.md",
    "architecture/modules/execution/README.md",
    "architecture/modules/evaluation/README.md",
    "architecture/modules/reasoning/case_solving_playbook.md",
    "architecture/modules/knowledge/domain_activation.md",
    "architecture/modules/execution/competition_delivery_playbook.md",
    "architecture/modules/intelligence/learning_loop.md",
    "architecture/modules/intelligence/winner_patterns.md",
    "benchmark/controlled_runs/CCB-01_p1_v010_replication/README.md",
    "benchmark/controlled_runs/CCB-01_p1_v010_replication/input_manifest.sha256",
    "tests/test_package.py",
    "references/research-findings.md", "references/niche-playbooks.md", "references/tools-and-data.md",
    "references/competitor-benchmark.md", "references/deep-competitor-teardown.md",
    "references/winner-research-register.md",
    "templates/case-intake.md", "templates/evidence-ledger.md",
    "templates/judge-scorecard.md", "templates/presentation-storyboard.md",
    "benchmark/README.md", "benchmark/run_protocol.md",
    "benchmark/common_rubric.md", "benchmark/case_registry.jsonl",
    "benchmark/replication_kit/README.md",
    "benchmark/replication_kit/evaluate_results.py",
]


def check_frontmatter(skill_text: str) -> list[str]:
    issues: list[str] = []
    lines = skill_text.splitlines()
    if len(lines) < 4 or lines[0].strip() != "---":
        return ["SKILL.md missing YAML frontmatter opening '---'."]
    try:
        end_idx = lines[1:].index("---") + 1
    except ValueError:
        return ["SKILL.md missing YAML frontmatter closing '---'."]
    fm = "\n".join(lines[1:end_idx])
    if f"name: {ROOT.name}" not in fm:
        issues.append(f"SKILL.md frontmatter 'name' does not match folder '{ROOT.name}'.")
    if "description:" not in fm:
        issues.append("SKILL.md frontmatter missing 'description'.")
    if len(lines) > 130:
        issues.append(f"SKILL.md exceeds 130 lines ({len(lines)} lines).")
    return issues


def check_manifest(manifest_path: Path) -> list[str]:
    if not manifest_path.is_file():
        return ["MANIFEST.sha256 missing."]
    mismatches: list[str] = []
    for raw in manifest_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        expected_hash, rel_path = line.split("  ", 1)
        target = (ROOT / (rel_path[2:] if rel_path.startswith("./") else rel_path)).resolve()
        if not target.is_file():
            mismatches.append(f"MISSING: {rel_path}")
            continue
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        if digest != expected_hash:
            mismatches.append(f"HASH MISMATCH: {rel_path}")
    return mismatches


def main() -> int:
    missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
    json_files = list((ROOT / "architecture" / "schemas").glob("*.json"))
    for schema_file in json_files:
        json.loads(schema_file.read_text(encoding="utf-8"))

    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8") if (ROOT / "SKILL.md").is_file() else ""
    fm_issues = check_frontmatter(skill_text) if skill_text else ["SKILL.md missing."]

    text_files = list(ROOT.rglob("*.md"))
    links: list[tuple[str, str]] = []
    for f in text_files:
        text = f.read_text(encoding="utf-8", errors="replace")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if target:
                links.append((f.relative_to(ROOT).as_posix(), target))

    broken = [
        (source, target)
        for source, target in links
        if not (ROOT / source).parent.joinpath(target).resolve().exists()
    ]
    manifest_issues = check_manifest(ROOT / "MANIFEST.sha256")

    print(f"Required assets: {len(REQUIRED) - len(missing)}/{len(REQUIRED)} present")
    print(f"Markdown files scanned: {len(text_files)}")
    print(f"Architecture JSON schemas parsed: {len(json_files)}")
    print(f"Local links checked: {len(links)}")
    print(f"Frontmatter issues: {len(fm_issues)}")
    print(f"Manifest issues: {len(manifest_issues)}")

    if missing:
        print("MISSING REQUIRED FILES:", *missing, sep="\n- ")
    if fm_issues:
        print("FRONTMATTER ISSUES:", *fm_issues, sep="\n- ")
    if broken:
        print("BROKEN LOCAL LINKS:", *[f"{a} -> {b}" for a, b in broken], sep="\n- ")
    if manifest_issues:
        print("MANIFEST ISSUES:", *manifest_issues[:20], sep="\n- ")

    if missing or fm_issues or broken or manifest_issues:
        return 1
    print("PACKAGE VALIDATION: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
