"""Reference and export configuration checks on a committed checkout."""
import importlib.util
import json
from pathlib import Path
import subprocess
import unittest
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"integration/reference_index.py"
spec=importlib.util.spec_from_file_location("reference_index",P)
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
class IntegrationTests(unittest.TestCase):
    def test_resource_commit_and_exact_identity(self):
        revision=subprocess.check_output(["git","-C",str(ROOT),"rev-parse","HEAD"]).decode().strip()
        index=r.resources(ROOT,revision)
        self.assertEqual(len(index),28)
        meta,text=index["AMM-C003"]
        self.assertIn("How to make a decision",text)
        self.assertEqual(meta["revision"],revision)
        self.assertNotIn("AMM-C999",index)
        self.assertTrue(all("/assurance/" not in v[0]["path"] for v in index.values()))
    def test_wrong_revision_rejected(self):
        with self.assertRaises(ValueError):r.resources(ROOT,"main")
    def test_export_boundary(self):
        config=json.loads((ROOT/"huggingface/export-config.json").read_text())
        self.assertEqual(len(config["files"]),28)
        self.assertIn("operating-contract/README.md",config["files"])
        self.assertIn("operating-contract/assessment-workflows.md",config["files"])
        self.assertIn("skills/assessment-management/SKILL.md",config["document_only_files"])
        self.assertTrue(all("/assurance/" not in p for p in config["files"]))
    def test_review_records_unique_and_pinned(self):
        d=json.loads((ROOT/"integration/source-review.json").read_text())
        rows=d["results"]
        self.assertEqual(len(rows),27)
        self.assertEqual(len({(x["repo"],x["path"]) for x in rows}),27)
        self.assertTrue(all(x["blob"]==x["current_blob"] and x["status"]=="unchanged" for x in rows))
