# Retrieval baseline — AI-Accessibility-Maturity-Model

Source pin: `151edf15db246e19e7f5edb6793adf7242da26f6`. 18 selected sources, 147 chunks in 1 compressed JSONL shard(s); 6 soft-target oversize chunks retained intact, 2 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development top-five chunk-hit: 27/28 (unchanged required floor: 25/28). V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 96.4% | 96.4% | 96.4% | 0.747 | 92.9% |
| fielded_lexical | 82.1% | 82.1% | 82.1% | 0.661 | 64.3% |
| lexical_fusion | 89.3% | 89.3% | 89.3% | 0.750 | 78.6% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 50.0% | 37.5% | 25.0% | 0.375 | 25.0% |
| fielded_lexical | 62.5% | 43.8% | 25.0% | 0.582 | 25.0% |
| lexical_fusion | 62.5% | 50.0% | 37.5% | 0.573 | 25.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

Phase 1 remediation: clarify the rationale in CF01 and the full name, acronym and proprietary-instrument limits in EX03. No scoring rules, evaluation questions, retrievers or floors were changed. Against the original development floors (BM25 0.661706, fielded lexical 0.652523, fusion 0.690278), all three MRR values pass; complete@5 also exceeds all three floors. Challenge complete@5 remains 25%, 25% and 37.5%, respectively (original 25% for all). Challenge MRR remains below the pre-Phase 1 baseline for all three; this is a diagnostic, not a gated metric. The public development cases informed the editorial remediation; these results are not an independent generalisation claim. Holdback V1 top-five hit is 4/8. Keep both challenge and holdback limitations visible, and obtain independent evaluation before promoting the review-only pack.

Observed floors are regression diagnostics, not targets or release criteria. The public challenge set is small. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, actual abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.

Environment: Python 3.12 and PyYAML 6.0.3. Existing repository tests run independently; only synthetic fixtures and local preview/export checks, no real publication.

Phase 2: the operating contract and synthetic fixture are direct reference dependencies, not independent retrieval passages. The 147-chunk corpus retains the previous development and challenge metrics exactly.

Phase 3: the assessment skills are a pinned direct dependency; the 147-chunk review index retains the Phase 2 retrieval scores exactly. No skill execution or independent evaluation is claimed.

Phase 4: the synthetic assessment review suite and evaluator are pinned direct dependencies, excluded from retrieval. The 147-chunk review index retains the Phase 3 retrieval scores exactly. These measurements are not agent workflow performance.

Phase 5: the integration guide, resource manifest, reference CLI, skill and specialist source review are direct reference dependencies, not additional independent retrieval passages. The 147-chunk review corpus retains all Phase 4 retrieval scores exactly. The challenge and holdback limitations remain; independent agent evaluation and practitioner pilot are outstanding.
