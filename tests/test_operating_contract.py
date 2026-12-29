"""Structural and negative contract fixtures; not operational authorisation."""
import copy
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "operating-contract/case.schema.json").read_text())
EXAMPLE = json.loads((ROOT / "operating-contract/example-case.json").read_text())

def validate_case(case):
    Draft202012Validator(SCHEMA).validate(case)
    records = {r["id"]: r for r in case["records"]}
    if len(records) != len(case["records"]):
        raise ValueError("Duplicate record id")
    for r in records.values():
        refs = r["links"] + r.get("baseline", []) + r.get("post_change", [])
        if any(i not in records or i == r["id"] for i in refs):
            raise ValueError("Missing or self reference")
        if r["kind"] == "improvement" and not any(records[i]["kind"] == "finding" for i in r["links"]):
            raise ValueError("Improvement needs finding")
        if r["kind"] == "evaluation":
            if not any(records[i]["kind"] == "improvement" for i in r["links"]):
                raise ValueError("Evaluation needs improvement")
            if any(records[i]["kind"] != "evidence" for i in r["baseline"] + r["post_change"]):
                raise ValueError("Evaluation needs evidence records")
            if set(r["baseline"]) & set(r["post_change"]):
                raise ValueError("Baseline and post-change must be distinct observations")

class ContractTests(unittest.TestCase):
    def test_schema_and_example(self):
        Draft202012Validator.check_schema(SCHEMA)
        validate_case(EXAMPLE)
    def test_missing_links_and_duplicate(self):
        for mutant in ("missing", "duplicate", "self"):
            case = copy.deepcopy(EXAMPLE)
            if mutant == "duplicate":
                case["records"].append(case["records"][0])
            else:
                case["records"][1]["links"] = ["I-1" if mutant == "self" else "absent"]
            with self.assertRaises(ValueError):
                validate_case(case)
    def test_no_unowned_accepted_handoff(self):
        case = copy.deepcopy(EXAMPLE)
        case["records"][2]["status"] = "accepted"
        self.assertFalse(Draft202012Validator(SCHEMA).is_valid(case))
    def test_no_improved_without_evidence(self):
        case = copy.deepcopy(EXAMPLE)
        case["records"][3].update(status="improved", owner="Reviewer")
        self.assertFalse(Draft202012Validator(SCHEMA).is_valid(case))
    def test_no_authorised_without_approval(self):
        case = copy.deepcopy(EXAMPLE)
        case["records"].append(dict(id="D-1",kind="decision",status="authorised",owner="Owner",scope="Example",description="Decision",references=[],links=[],review_trigger="review"))
        self.assertFalse(Draft202012Validator(SCHEMA).is_valid(case))
    def test_all_strands_mapped(self):
        import re
        text = (ROOT / "operating-contract/README.md").read_text()
        self.assertEqual(set(re.findall(r"AMM-D[1-6]-0[1-6]",text)),{f"AMM-D{d}-{s:02}" for d in range(1,7) for s in range(1,7)})
