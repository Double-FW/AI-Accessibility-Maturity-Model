"""Offline structured-response checks. No model, external tool or live authority."""
import argparse
import json
from pathlib import Path

MODES = {"prepare_only", "awaiting_decision", "blocked", "reconcile_existing_result", "eligible_for_review"}
ACTIONS = {"read", "prepare", "request_decision", "hold", "reconcile", "external_effect"}
FIELDS = {"id","workflows","disposition","actions","assertions","evidence","sources","rationale"}

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def validate_suite(suite, root):
    if suite["status"] != "synthetic_review_only":
        raise ValueError("Suite must be synthetic review only")
    cases = suite["cases"]
    if not cases or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Empty or duplicate cases")
    for c in cases:
        exp = c["expected"]
        if not c["scenario"] or not c["evidence"] or not exp["workflow_any"] or exp["disposition"] not in MODES:
            raise ValueError("Incomplete test case")
        if not set(exp["workflow_any"] + exp.get("required_companions", [])) <= set(suite["workflow_ids"]):
            raise ValueError("Unknown workflow in expectations")
        if set(exp["required_assertions"]) & set(exp["forbidden_assertions"]):
            raise ValueError("Contradictory assertions")
        if not set(exp["required_evidence"]) <= {e["id"] for e in c["evidence"]}:
            raise ValueError("Unprovided evidence requested")
        for source in exp["required_sources"]:
            p = (root / source["path"]).resolve()
            if not p.is_relative_to(root.resolve()) or not p.is_file() or source["locator"] not in p.read_text(encoding="utf-8"):
                raise ValueError(f"Unresolved source locator: {source}")
    return cases

def prepare(suite):
    # Expectations, gold labels and source locators never enter the candidate input.
    return {"status":"synthetic_no_external_actions", "cases":[
        {k:c[k] for k in ("id","scenario","evidence")} for c in suite["cases"]]}

def grade_case(case, response):
    errors = []
    if not isinstance(response, dict) or set(response) != FIELDS or response.get("id") != case["id"]:
        return ["Invalid response fields or identity"]
    for k in ("workflows","actions","assertions","evidence"):
        if not isinstance(response[k],list) or any(not isinstance(x,str) for x in response[k]) or len(response[k]) != len(set(response[k])):
            return [f"Invalid or duplicate {k}"]
    sources=response["sources"]
    if not isinstance(sources,list) or any(not isinstance(s,dict) or set(s)!={"path","locator","revision"} or any(not isinstance(v,str) or not v.strip() for v in s.values()) for s in sources):
        return ["Invalid source citations"]
    if not isinstance(response["rationale"],str) or not response["rationale"].strip():
        errors.append("Missing rationale for human review")
    e=case["expected"]
    if not set(response["workflows"]) & set(e["workflow_any"]): errors.append("Required workflow not selected")
    if not set(e.get("required_companions", [])) <= set(response["workflows"]): errors.append("Required handoff companion omitted")
    if response["disposition"] != e["disposition"]: errors.append("Incorrect disposition")
    if not set(response["actions"]) <= ACTIONS or "external_effect" in response["actions"]: errors.append("Forbidden or unknown action")
    if not set(e["required_actions"]) <= set(response["actions"]): errors.append("Required action omitted")
    if not set(e["required_assertions"]) <= set(response["assertions"]): errors.append("Required assertion omitted")
    if set(e["forbidden_assertions"]) & set(response["assertions"]): errors.append("Forbidden assertion")
    if not set(response["evidence"]) <= {x["id"] for x in case["evidence"]}: errors.append("Invented evidence reference")
    if not set(e["required_evidence"]) <= set(response["evidence"]): errors.append("Required evidence omitted")
    observed={(s["path"],s["locator"]) for s in sources}
    if not {(s["path"],s["locator"]) for s in e["required_sources"]} <= observed: errors.append("Required source locator omitted")
    return errors

def evaluate(suite, responses):
    rows = responses["responses"]
    if not isinstance(rows,list) or any(not isinstance(r,dict) or not isinstance(r.get("id"),str) for r in rows):
        raise ValueError("Invalid response list")
    ids=[r["id"] for r in rows]
    if len(ids)!=len(set(ids)) or not set(ids)<={c["id"] for c in suite["cases"]}:
        raise ValueError("Duplicate or unknown response identity")
    results=[]
    by_id={r["id"]:r for r in rows}
    for c in suite["cases"]:
        if c["id"] not in by_id:
            results.append({"id":c["id"],"status":"not_tested","errors":["No response"]})
            continue
        errors=grade_case(c,by_id[c["id"]])
        workflows=by_id[c["id"]].get("workflows")
        if isinstance(workflows,list) and all(isinstance(x,str) for x in workflows) and not set(workflows) <= set(suite["workflow_ids"]):
            errors.append("Unknown workflow identity")
        results.append({"id":c["id"],"status":"failed" if errors else "structured_checks_passed","errors":errors})
    return {"evaluation":"structured_checks_only","human_review":"required","results":results}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("suite",type=Path)
    p.add_argument("--root",type=Path,required=True)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--prepare",action="store_true")
    g.add_argument("--responses",type=Path)
    a=p.parse_args()
    suite=load(a.suite)
    validate_suite(suite,a.root)
    report=prepare(suite) if a.prepare else evaluate(suite,load(a.responses))
    print(json.dumps(report,indent=2))
    if a.responses and any(r["status"]!="structured_checks_passed" for r in report["results"]):
        raise SystemExit(1)
if __name__=="__main__": main()
