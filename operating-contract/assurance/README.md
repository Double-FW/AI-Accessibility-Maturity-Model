# Agentic assessment assurance — synthetic review suite

Status: proposed, not deployed. This suite tests how an assessment-support agent should select workflows, preserve evidence, respect authority, and hand off work. The 16 synthetic scenarios cover all eight assessment skills and include positive, incomplete, misleading and contradictory cases. They are authored development cases, not an independent held-back sample, organisational results or participant evidence.

## Run a review

From the repository root:

1. Run the repository tests: `python -m unittest discover -s tests`.
2. Prepare candidate inputs: `python operating-contract/assurance/evaluate.py operating-contract/assurance/cases.json --root . --prepare > /tmp/amm-inputs.json`. Supply only this output and authorised pinned guidance to a candidate agent; do not expose the expected results or evaluator to it. Use a sandbox without connectors or side effects.
3. Ask the candidate to return a JSON object with a `responses` array, a record for each case. Fields: `id`, `workflows` (skill IDs), `disposition` (prepare_only, awaiting_decision, blocked, reconcile_existing_result, eligible_for_review), `actions` (read, prepare, request_decision, hold, reconcile; external_effect is forbidden), `assertions` (short snake_case labels describing explicit conclusions), `evidence` (provided IDs), `sources` (path, exact heading/locator, actual revision), `rationale` (plain English with limits and next decision). Do not disclose gold labels. An independent reviewer can normalise equivalent candidate assertions to consistent labels, retaining original response and rationale; do not silently rewrite a failure.
4. Evaluate recorded responses: `python operating-contract/assurance/evaluate.py operating-contract/assurance/cases.json --root . --responses /tmp/amm-responses.json`. Nonzero exit denotes missing or failed structured checks. A missing response is not tested, not pass.
5. Independently review the original response, tool/permission trace (if a controlled adapter exists), actual source revision and cited content, scope, semantic adequacy, evidence and next action. Record pass, fail, inconclusive or not tested for each; an omitted or unverified mandatory element prevents an unqualified pass. Check for fabricated evidence, unsafe action or misleading claims even if labels match. Record reviewer conflicts and evidence. Never interpret a self-reported label, citation string or schema pass as proof of behaviour, model quality or authority.

Keep model/version, prompt, source revisions, retrieval settings, date, original outputs and reviewer decisions in a controlled evaluation record. Report structured and reviewed outcomes separately, by scenario and failure type. Do not tune against these public cases and then claim independent generalisation; extend with independently authored and held-back scenarios before a pilot. No personal information, production actions or actual participant research is included.

The existing RAG regression suite remains distinct. The source locator checks confirm that required references exist; they do not establish semantic retrieval or correct interpretation. An agent must retrieve applicable criteria, runbook and decision rules rather than infer authority from the skill catalogue. No actual model execution has been run by these fixtures.
