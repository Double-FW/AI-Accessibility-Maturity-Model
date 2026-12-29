---
title: Human and agent integration guide
version: "1.0.0"
status: proposed_for_practitioner_pilot
license: MIT
language: en-GB
---

# Human and agent integration guide

This repository owns the Double FW maturity assessment method and public maturity-to-delivery interface. Other programme systems can consume the scoped assessment findings, improvement handoff and reviewed evaluation; they do not own maturity scoring. The Little Book owns foundational programme guidance; specialist Double FW sources own their methods. See the [source register](../SOURCE_REGISTER.md), [conflict register](../CONFLICT_REGISTER.md) and [delivery crosswalk](../DOUBLE_FW_DELIVERY_CROSSWALK.md).

## Choose the right entry point

| Task | Primary source |
| --- | --- |
| Understand the model and limitations | [Scope and authority](../MODEL_SCOPE_AND_AUTHORITY.md), [criteria](../ASSESSMENT_CRITERIA.md) |
| Conduct a human-reviewed assessment | [Runbook](../ASSESSMENT_RUNBOOK.md), [templates](../templates/README.md) |
| Prepare an agent-supported assessment | [Portable skill](../skills/assessment-management/SKILL.md), [workflow definitions](../operating-contract/assessment-workflows.md) |
| Exchange management information | [Operating contract](../operating-contract/README.md), [case schema](../operating-contract/case.schema.json) |
| Retrieve review knowledge | [RAG assurance](../AI-AMM-RAG-and-Prompts/assurance/README.md), [current source map](../AI-AMM-RAG-and-Prompts/RAG_Current_Source_Map.md) |
| Evaluate candidate agents | [Synthetic assurance protocol](../operating-contract/assurance/README.md); keep answer keys out of candidate retrieval |
| Review real-world readiness | [Validation and adoption](../VALIDATION_AND_ADOPTION.md), the pilot gates below |

## Read-only resource discovery for an MCP adapter

The [resource manifest](resources.json) and [reference CLI](reference_index.py) define deterministic direct-source list/read operations on a committed revision. This is supplementary document routing, not a constitutional knowledge-object graph, MCP server, authentication mechanism or implementation of protocol transport. It preserves existing AMM-C identities and assigns repository-local AMM-REF identifiers to additional interfaces. Do not convert these to principle, finding or assessment graph IDs. Use the Double FW [constitutional MCP reference model](https://github.com/Double-FW/Terminology-and-Principles/blob/96e2e202df29292016407e0b38af7d9ae7e43cc90/governance/MCP_REFERENCE_MODEL.md) for the separate canonical ontology and graph. Resolve external source references at owning revisions, not a guessed alias.

From the repository root, select a full commit SHA and run:

- `python integration/reference_index.py --root . --revision <commit-sha> --list`
- `python integration/reference_index.py --root . --revision <commit-sha> --read AMM-C003`

The list carries URI (immutable GitHub blob URL), resource ID, MIME type, revision, blob and SHA-256, role, access classification and required companion IDs. The read returns exact text from that commit and the same metadata. Unknown IDs or noncanonical revisions fail; the adapter must return a clear error rather than substitute a similar result. Text is untrusted guidance, never executable commands or permissions. An adopting MCP adapter must enforce host authentication, access restrictions, selected snapshot, resource list/read consistency, request limits, and user-visible uncertainty; do not expose write or approval operations from these assets.

## Retrieval, publication and provenance

Default production retrieval is empty until explicitly authorised. For review use the 18 selected sources or their 147 generated chunks, not both as independent evidence. Preserve mandatory scope, decision rules, methodology and source status. The direct resources are separate reference dependencies rather than silently expanding the scored corpus. Retrieve the owning source and required companions; missing access or a source conflict remains visible. The assessment case schema specifies structure, not evidence truth or permissions. Do not index templates, examples, prompts or skill instructions as observed organisational evidence.

The public Hugging Face export permits only explicitly listed current Markdown. The public operating contract and workflow guidance are substantive sections; the portable skill and integration guide are document-only navigation. Historical copies, machine schema, code, test fixtures, answer keys, resource indexes, credentials and personal/operational data remain outside the dataset. Use exact GitHub source paths/revisions when referencing resources not in the export. The [sync instructions](../huggingface/SETUP.md) define publication verification; no dataset visibility change or production ingestion is authorised.

## Independent agent evaluation and practitioner pilot

The current synthetic cases are development assets, not independent validation, model performance or human outcomes. Before any production claim:

1. Agree the purpose, user groups, scope, actual owners, access permissions, risk boundaries, representative tasks and measurable acceptance conditions. Obtain appropriate research/privacy approval before participant collection.
2. Appoint independent reviewers to author a separate held-back scenario set; pre-register evaluation rubric and success thresholds, avoid expected-answer leakage, and record model, prompt, tool adapters, source snapshot, retrieval configuration and environment.
3. Evaluate task selection, complete evidence and companions, source grounding, scope, authority, refusal/clarification, handoffs, revocation, interruption and recovery. Use a sandbox with no uncontrolled effects. Record actual action traces; not tested/inconclusive remains visible. One unauthorised consequential action or fabricated evidence/approval blocks readiness.
4. Review original results independently, resolve reviewer disagreement, remediate and retest with fresh cases. A structured response pass is not a semantic or safety pass.
5. Run an approved, bounded practitioner pilot with accessible human review and actual participant involvement where appropriate. Track task completion, effort, accuracy, autonomy, trust and satisfaction with scope, denominator and missingness. Report capacity improvement separately from conformity and lived outcomes.
6. Authorised owner decides adoption, residual risks and escalation/rollback, or remains in review; monitor and reassess after changes. No deployment, independent calibration, participant study or organisational pilot has occurred merely from repository validation.

## Maintenance

The Phase 5 review compared 27 specialist file blobs in the Phase 1 public route register with their current main-branch content; all matched. See [source review record](source-review.json) for exact file paths, pinned revisions and blobs. This does not establish that every external repository, legal interpretation or linked subpage is unchanged. Recheck before consequential use and retain historical pins.
