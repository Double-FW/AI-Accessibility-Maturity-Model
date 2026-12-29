"""Specification checks only; no workflow or participant execution."""
import re
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "operating-contract/assessment-workflows.md"
class AssessmentWorkflowTests(unittest.TestCase):
    def test_eight_unique_skills(self):
        ids = re.findall(r"^## (AMM-WF-\d{2})\b", DOC.read_text(), re.M)
        self.assertEqual(ids, [f"AMM-WF-{i:02}" for i in range(1,9)])
    def test_each_skill_has_gate_and_output(self):
        for part in re.split(r"^## AMM-WF-\d{2}", DOC.read_text(), flags=re.M)[1:]:
            for label in ("Trigger/input", "Dependencies", "Agent work", "Human gate", "Output and success"):
                self.assertIn(f"**{label}:**",part)
    def test_runbook_routes_exist(self):
        actual = set(re.findall(r"^## (A\d{2})\b",(ROOT/"ASSESSMENT_RUNBOOK.md").read_text(),re.M))
        self.assertEqual(set(re.findall(r"\bA0[1-8]\b",DOC.read_text())),actual)
    def test_no_missing_local_links(self):
        for link in re.findall(r"\]\(([^)]+)\)",DOC.read_text()):
            if not link.startswith("https:"):
                self.assertTrue((DOC.parent/link.split("#")[0]).is_file(),link)
