#!/usr/bin/env python3
"""Offline structural tests for the portable skill package (stdlib only)."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import py_compile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_version_and_skill_metadata(self):
        self.assertEqual((ROOT / "VERSION").read_text(encoding="utf-8").strip(), "0.16.0")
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

    def test_v012_open_sources_and_register_present(self):
        tools_ref = (ROOT / "references/tools-and-data.md").read_text(encoding="utf-8")
        self.assertIn("MOSPI", tools_ref)
        register = (ROOT / "references/winner-research-register.md").read_text(encoding="utf-8")
        self.assertIn("SM-01", register)
        patterns = (ROOT / "architecture/modules/intelligence/winner_patterns.md").read_text(encoding="utf-8")
        for wp in ("WP-20", "WP-21", "WP-22"):
            self.assertIn(wp, patterns)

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


    def test_v014_deck_craft_tools_and_practice_directory(self):
        tools_ref = (ROOT / "references/tools-and-data.md").read_text(encoding="utf-8")
        self.assertIn("accessed Dec 2026", tools_ref)
        self.assertIn("Quadrant Rule", tools_ref)
        self.assertIn("initiating coverage report", tools_ref)
        for tool in ("Elicit AI", "NotebookLM", "Napkin AI", "Flourish", "Flaticon"):
            self.assertIn(tool, tools_ref)
        practice_ref = (ROOT / "references/practice-casebooks.md").read_text(encoding="utf-8")
        self.assertIn("RCS GUESSTIMATE BOOK.pdf", practice_ref)
        self.assertIn("Do not copy or bundle", practice_ref)
        self.assertIn("RRRN", practice_ref)
        patterns = (ROOT / "architecture/modules/intelligence/winner_patterns.md").read_text(encoding="utf-8")
        for wp in ("WP-23", "WP-24", "WP-25"):
            self.assertIn(wp, patterns)
        exec_pb = (ROOT / "architecture/modules/execution/competition_delivery_playbook.md").read_text(encoding="utf-8")
        self.assertIn("Single-Slide Mode", exec_pb)


    def test_v015_red_team_rubric_archetypes_and_domain_matrix(self):
        rt = (ROOT / "references/red-team-rubric.md").read_text(encoding="utf-8")
        self.assertIn("What NOT to Critique", rt)
        self.assertIn("template residue", rt)
        arch = (ROOT / "references/slide-archetypes.md").read_text(encoding="utf-8")
        self.assertIn("Two-Chart Workhorse", arch)
        self.assertIn("Moneyshot Climax", arch)
        niche = (ROOT / "references/niche-playbooks.md").read_text(encoding="utf-8")
        self.assertIn("Quick Domain Audit Matrix", niche)
        for domain in ("Marketing / GTM", "M&A / Finance", "Operations / Supply Chain", "Policy / Trade / IR", "Social Impact / ESG", "Strategy / Market Entry"):
            self.assertIn(domain, niche)


    def test_v016_reconcile_deliverable_polish_and_residue_checks(self):
        script = ROOT / "scripts" / "reconcile_deliverable.py"
        with tempfile.TemporaryDirectory() as td:
            draft = Path(td) / "draft.md"
            draft.write_text(
                "## Slide 1: Expand Tier-2 retention to drive 18% lift (E-01)\n"
                "Source: World Bank Open Data (worldbank.org), accessed Dec 2026\n"
                "## Slide 2: Overview\n"
                "Source: old blog post\n"
                "TODO fill in Tesla figure [Insert number]\n",
                encoding="utf-8",
            )
            res = subprocess.run(
                [sys.executable, str(script), str(draft), "--strict-polish", "--forbidden-terms", "Tesla,GM"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 1)
            self.assertIn("Unreplaced placeholder(s) found", res.stdout)
            self.assertIn("Possible copy-paste template residue term(s): Tesla", res.stdout)
            self.assertIn("Action-title check: 1/2 sentence-length", res.stdout)
            self.assertIn("1/2 quantified", res.stdout)
            self.assertIn("1 Source line(s) do not match", res.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
