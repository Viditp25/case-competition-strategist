#!/usr/bin/env python3
"""Run CCB-01/02/03 benchmark cases in isolated fresh Codex runs (stdlib only).

Default mode builds isolated per-(case, arm) prompt bundles and prints the exact
commands (safe dry-run). Pass --execute to invoke `codex exec` in a fresh temp
directory for every run so cases and arms never leak context into each other.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SKILL_ROOT = Path(__file__).resolve().parents[1]
CASES_DIR = SKILL_ROOT / "benchmark" / "cases"
PROMPTS_DIR = SKILL_ROOT / "benchmark" / "replication_kit" / "prompts"

CASE_MAP = {
    "CCB-01": "CCB-01_tesla-global-expansion-2021.md",
    "CCB-02": "CCB-02_costco-market-entry-2024.md",
    "CCB-03": "CCB-03_starbucks-china-2025.md",
}
ARM_PROMPTS = {
    "A": "01_ARM_A_BASELINE.md",
    "B": "02_ARM_B_SKILL.md",
    "C": "03_ARM_C_FULL_WORKFLOW.md",
}


def build_prompt(case_id: str, arm: str) -> str:
    common = (PROMPTS_DIR / "00_COMMON_TASK.md").read_text(encoding="utf-8")
    arm_text = (PROMPTS_DIR / ARM_PROMPTS[arm]).read_text(encoding="utf-8")
    case_text = (CASES_DIR / CASE_MAP[case_id]).read_text(encoding="utf-8")
    return (
        f"# ISOLATED BENCHMARK RUN: {case_id} | ARM {arm}\n\n"
        f"{common.strip()}\n\n"
        f"---\n\n{arm_text.strip()}\n\n"
        f"---\n\n{case_text.strip()}\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Isolated batch runner for CCB-01/02/03.")
    parser.add_argument("--cases", nargs="+", default=["CCB-01", "CCB-02", "CCB-03"], choices=sorted(CASE_MAP))
    parser.add_argument("--arms", nargs="+", default=["B", "C"], choices=sorted(ARM_PROMPTS))
    parser.add_argument("--out-dir", type=Path, help="Output directory (defaults to benchmark/raw_outputs/<utc_ts>).")
    parser.add_argument("--execute", action="store_true", help="Invoke `codex exec` for each isolated run.")
    args = parser.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = (args.out_dir or (SKILL_ROOT / "benchmark" / "raw_outputs" / ts)).resolve()
    bundles_dir = out_dir / "prompt_bundles"
    bundles_dir.mkdir(parents=True, exist_ok=True)

    codex_bin = shutil.which("codex")
    if args.execute and not codex_bin:
        print("ERROR: `codex` CLI not found on PATH. Re-run without --execute to generate bundles only.", file=sys.stderr)
        return 2

    results: list[dict[str, str | int]] = []
    for case_id in args.cases:
        for arm in args.arms:
            prompt_file = bundles_dir / f"{case_id}_ARM_{arm}_prompt.md"
            prompt_text = build_prompt(case_id, arm)
            prompt_file.write_text(prompt_text, encoding="utf-8")
            output_file = out_dir / f"{case_id}_ARM_{arm}_output.md"

            if not args.execute:
                print(f"[DRY-RUN] Prepared {prompt_file.name} -> would write {output_file.name}")
                results.append({"case": case_id, "arm": arm, "status": "PREPARED", "prompt": prompt_file.name})
                continue

            with tempfile.TemporaryDirectory(prefix=f"ccs_{case_id}_{arm}_") as tmp_dir:
                cmd = [
                    codex_bin,
                    "exec",
                    "--skip-git-repo-check",
                    "-C",
                    tmp_dir,
                    "-o",
                    str(output_file),
                    prompt_text,
                ]
                print(f"[RUN] {case_id} Arm {arm} (isolated cwd={tmp_dir})...")
                proc = subprocess.run(cmd, capture_output=True, text=True)
                status = "OK" if proc.returncode == 0 and output_file.is_file() else "ERROR"
                results.append({"case": case_id, "arm": arm, "status": status, "returncode": proc.returncode})
                if status != "OK":
                    (out_dir / f"{case_id}_ARM_{arm}_stderr.log").write_text(proc.stderr, encoding="utf-8")

    summary_path = out_dir / "batch_summary.json"
    summary_path.write_text(json.dumps({"timestamp_utc": ts, "executed": args.execute, "runs": results}, indent=2) + "\n", encoding="utf-8")
    print(f"Summary written to {summary_path} ({len(results)} runs).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
