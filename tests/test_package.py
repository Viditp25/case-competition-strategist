#!/usr/bin/env python3
"""Offline structural tests for the portable skill package (stdlib only)."""
from pathlib import Path
import json
import py_compile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_version_and_skill_metadata(self):
        self.assertEqual((ROOT / "VERSION").read_text(encoding="utf-8").strip(), "0.11.0")
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: case-competition-strategist", skill)
        self.assertIn("Do not trigger", skill)
        self.assertIn("### Component boundaries", skill)
        self.assertLessEqual(len(skill.splitlines()), 130)

    def test_codex_openai_yaml_exists(self):
        cfg = ROOT / "agents" / "openai.yaml"
        self.assertTrue(cfg.is_file())
        content = cfg.read_text(encoding="utf-8")
        self.assertIn("display_name:", content)
        self.assertIn("allow_implicit_invocation:", content)

    def test_helper_scripts_compile(self):
        for name in ("init_case_workspace.py", "check_evidence_ledger.py", "reconcile_deliverable.py", "run_benchmark_batch.py"):
            script = ROOT / "scripts" / name
            self.assertTrue(script.is_file(), f"Missing script: {name}")
            py_compile.compile(str(script), doraise=True)

    def test_five_modules_exist_and_are_independent(self):
        for name in ("knowledge", "reasoning", "intelligence", "execution", "evaluation"):
            content = (ROOT / "architecture" / "modules" / name / "README.md").read_text(encoding="utf-8")
            self.assertIn("## Inputs", content)
            self.assertIn("## Workflow", content)
            self.assertIn("## Output", content)
            self.assertIn("## Quality gates", content)
            self.assertIn("## Independent tests", content)

    def test_domain_activation_has_routing_table(self):
        content = (ROOT / "architecture/modules/knowledge/domain_activation.md").read_text(encoding="utf-8")
        self.assertIn("## Decision-problem routing table", content)

    def test_detailed_playbooks_are_externalised(self):
        for rel in (
            "architecture/modules/reasoning/case_solving_playbook.md",
            "architecture/modules/knowledge/domain_activation.md",
            "architecture/modules/execution/competition_delivery_playbook.md",
            "architecture/modules/intelligence/learning_loop.md",
            "architecture/modules/intelligence/winner_patterns.md",
        ):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_json_schemas_parse(self):
        for path in (ROOT / "architecture" / "schemas").glob("*.json"):
            schema = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(schema.get("type"), "object")
            self.assertIn("properties", schema)

    def test_v010_replication_is_not_marked_complete(self):
        run_file = ROOT / "benchmark/controlled_runs/CCB-01_p1_v010_replication/run_status.csv"
        lines = run_file.read_text(encoding="utf-8").strip().splitlines()
        self.assertEqual(len(lines), 5)
        for line in lines[1:]:
            self.assertIn(",NOT_RUN,", line)

    def test_historical_cutoff_is_present(self):
        readme = (ROOT / "benchmark/controlled_runs/CCB-01_p1_v010_replication/README.md").read_text(encoding="utf-8")
        self.assertIn("20 April 2021", readme)


if __name__ == "__main__":
    unittest.main(verbosity=2)
