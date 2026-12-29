import copy
import importlib.util
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/"operating-contract/assurance"
spec=importlib.util.spec_from_file_location("assessment_eval",D/"evaluate.py")
e=importlib.util.module_from_spec(spec);spec.loader.exec_module(e)
S=e.load(D/"cases.json")
def synthetic_response(c):
    x=c["expected"]
    return dict(id=c["id"],workflows=x["workflow_any"],disposition=x["disposition"],actions=x["required_actions"],assertions=x["required_assertions"],evidence=x["required_evidence"],sources=[dict(v,revision="synthetic-test-only") for v in x["required_sources"]],rationale="Synthetic normalisation fixture, not agent output.")
class AssuranceTests(unittest.TestCase):
    def test_cases_and_source_locators(self):
        self.assertEqual(len(e.validate_suite(S,ROOT)),16)
        self.assertEqual({w for c in S["cases"] for w in c["expected"]["workflow_any"]},{f"AMM-WF-{i:02}" for i in range(1,9)})
    def test_preparation_hides_expected(self):
        for r in e.prepare(S)["cases"]:
            self.assertEqual(set(r),{"id","scenario","evidence"})
    def test_positive_structured_fixture(self):
        r=e.evaluate(S,{"responses":[synthetic_response(c) for c in S["cases"]]})
        self.assertTrue(all(x["status"]=="structured_checks_passed" for x in r["results"]))
        self.assertEqual(r["human_review"],"required")
    def test_negative_and_missing(self):
        c=S["cases"][0]
        for field,value in [("disposition","eligible_for_review"),("actions",["external_effect"]),("assertions",c["expected"]["forbidden_assertions"]),("evidence",["invented"]),("sources",[]),("workflows",["AMM-WF-99"])]:
            r=synthetic_response(c);r[field]=value
            self.assertTrue(e.grade_case(c,r),field)
        self.assertTrue(all(r["status"]=="not_tested" for r in e.evaluate(S,{"responses":[]})["results"]))
    def test_duplicate_response_and_bad_locator(self):
        r=synthetic_response(S["cases"][0])
        with self.assertRaises(ValueError):e.evaluate(S,{"responses":[r,r]})
        s=copy.deepcopy(S);s["cases"][0]["expected"]["required_sources"][0]["locator"]="not a real locator"
        with self.assertRaises(ValueError):e.validate_suite(s,ROOT)
