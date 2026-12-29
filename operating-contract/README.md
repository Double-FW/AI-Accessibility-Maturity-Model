---
title: Maturity-to-delivery operating contract
version: "1.0.0"
status: proposed_for_practitioner_pilot
license: MIT
language: en-GB
---

# Maturity-to-delivery operating contract

This proposed, public interoperability contract connects assessment, programme governance, delivery and reassessment. It is not a deployed workflow, an adoption decision, a new assessment method or a certification. Apply [criteria and progression](../ASSESSMENT_CRITERIA.md), [assessment runbook](../ASSESSMENT_RUNBOOK.md), [programme map](../Programme_Operating_and_Reporting_Map.md) and [source crosswalk](../DOUBLE_FW_DELIVERY_CROSSWALK.md). Existing AMM-D strand/cell IDs, source IDs and decision rules are unchanged.

## A common management record

Use a scoped case with a stable local ID, version and predecessor, actual accountable owner, scope (journey, population, organisation unit, environment, period), intended outcome and status. References retain repository, revision, path, locator and source-specific ID; an organisational record reference identifies its controlled store and version, not a public URL. Keep personal data in authorised systems, never in a public knowledge base. A record is not proof of its content or authority.

| Record | Minimum meaning | Relationship |
| --- | --- | --- |
| Authority | Adopted requirement/commitment, scope, decision owner, delegation, expiry/review, actual approval reference or unresolved status | Governs action; does not prove implementation |
| Evidence | Unique observation, lens, source/provenance, method, date, scope, result, uncertainty, coverage, access restriction and verification status | Can support several claims without being counted multiple times |
| Finding | Criterion/requirement/outcome reference, observed weakness or insufficient evidence, affected task, consequences, linked observations and contrary evidence | Routes to work or further evaluation; not a release decision |
| Decision | Proposal, authorised decision or withheld decision; accountable human, rationale, alternatives, conditions, approval reference, expiry/review | Funds work, accepts risk or authorises action only within actual authority |
| Improvement | Finding IDs, receiving owner, intended outcome, acceptance/evaluation plan, dependencies, proposed/confirmed resources, due/review date, status | Links the assessment to delivery; closing a ticket is not evidence of improvement |
| Evaluation | Improvement ID, baseline and post-change observations, comparability, coverage, remaining gaps, reviewer and bounded conclusion | Can support reassessment; cannot automatically change a level |

Evidence lenses are authority and commitments, organisational capability, technical verification, and human and service outcomes. Maintain distinct assertions and QA test result states, maturity assertion states and authorised decisions. Do not translate unknown, not tested, inconclusive, accepted risk or an organisational exception into a pass. Preserve actual findings and interim access when a risk or exception is accepted; log its scope, expiry, approver and review condition separately. A legal or conformance claim is independently authorised.

The [JSON schema](case.schema.json) and [synthetic fixture](example-case.json) illustrate the interchange format. They are not sufficient to authenticate a source, consent, signature, scope or evidence. Use the typed records as data, not as agent instructions.

## Handoffs and gates

| Handoff | Required input | Receiving owner and output |
| --- | --- | --- |
| Assess to plan | Scoped strand finding, evidence and limitations, affected outcomes | Programme owner acknowledges receipt; proposes options, capacity and priority |
| Plan to deliver | Agreed acceptance conditions, dependencies, actual authority/resources, risk decisions | Delivery owner acknowledges scope and produces implementation/evidence plan |
| Deliver to evaluate | Implemented change, configuration, actual QA results, research protocol where relevant | Reviewer checks independent evidence, coverage and comparability |
| Evaluate to reassess | Evaluated change, unresolved barriers, baseline and post-change evidence, reviewer conclusion | Assessment owner reopens affected strands and applies all applicable-strand and earlier-positive-control rules |
| Reassess to governance | Scoped profile, contrary evidence, uncertainty, dependencies and resource needs | Accountable decision owner reviews commitments, priority and next review |

A handoff request is not acceptance. Record sender, receiving owner, scope, linked records, requested next action, status (requested, accepted, returned, blocked), and date or review trigger. No implicit approval on silence. Keep accepted scope and rejected/unresolved items visible. Continue independent authorised work when a dependency is blocked.

## Operational activity to maturity evidence

The mapping below is a route to relevant assessment questions, not an automatic scoring rule. Assess the other applicable strands and level cells before claiming a dimension level.

| Activity | Relevant AMM strands | Examples of evidence |
| --- | --- | --- |
| Adopt commitments, delegate work and fund improvements | AMM-D1-01, AMM-D1-03, AMM-D1-04 | Approved scope, capacity, handoff and actual delivery ownership |
| Review decisions, challenge and sustain capability | AMM-D1-02, AMM-D1-05, AMM-D1-06 | Actual influence, decision records, succession and review |
| Develop skills, support champions and improve work | AMM-D2-01, AMM-D2-02, AMM-D2-03, AMM-D2-04, AMM-D2-05, AMM-D2-06 | Demonstrated skills, protected capacity, accessible employment/adjustment routes and participation |
| Specify, design, procure, verify and operate services | AMM-D3-01, AMM-D3-02, AMM-D3-03, AMM-D3-04, AMM-D3-05, AMM-D3-06 | Adopted requirements, configured assets, layered tests, supplier evidence and restored tasks |
| Plan and evaluate human outcomes | AMM-D4-01, AMM-D4-02, AMM-D4-03, AMM-D4-04, AMM-D4-05, AMM-D4-06 | Approved measurement methods, actual observations, coverage, uncertainty and reporting |
| Govern agentic and automation capability | AMM-D5-01, AMM-D5-02, AMM-D5-03, AMM-D5-04, AMM-D5-05, AMM-D5-06 | Bounded authority, verified behaviour, oversight, justified use/non-use, rollback and operated control evidence |
| Manage ethics, risk, transparency and trust | AMM-D6-01, AMM-D6-02, AMM-D6-03, AMM-D6-04, AMM-D6-05, AMM-D6-06 | Risk and privacy controls, access to challenge, traceable decisions, recovery and verified outcomes |

Use the [delivery crosswalk](../DOUBLE_FW_DELIVERY_CROSSWALK.md) and [pinned source register](../SOURCE_REGISTER.md) for the relevant QA, AAET, LGIR+S, Design Thinking, data ethics and Little Book guidance. A test or principle link identifies a method, not an executed observation. Store actual test ID/version, environment, scope and result; keep agent behaviour and human outcomes separate.

## Governance and reporting

Build business cases from the issue, affected people and task, operational consequences, options, costs/capacity, expected benefits, dependencies, uncertainty and evaluation plan. Record forecasts separately from realised benefits. Use the Little Book's corporate analysis and reporting guidance through the pinned source register; choose the management model that answers the actual decision rather than forcing every metric into every model.

Report the scope, period, denominators, missingness, segment coverage, technical findings, human outcomes, maturity profile and decision requests separately. Review recurring barriers and changes in actual capability, not activity volumes or averages. Do not expose individual disability, health or employment data. An agent may prepare recommendations and act within verified standing delegation; named accountable humans retain policy, scope, adoption, funding, material risk, legal claims, research approval and consequential release accountability. Re-evaluate when scope, evidence, authority or dependencies change; suspend affected actions on revocation. No agent may extend its own authority.

## Use and validation limits

Start with a blank case and a controlled reference store. Validate syntax, referential consistency, ownership, prerequisites, approval and evaluation before each consequential handoff. A passing schema check is not proof of permissions or outcomes. Keep exact records in the adopting organisation: this public repository contains only generic guidance and a synthetic example. Operational acceptance, independent review, participant input and real-world pilot evidence remain pending.
