# Retrieval baseline — AI-Accessibility-Maturity-Model

Source pin: `58e0d511413d46994eae0472aa5bbb6409a14fd8`. 18 selected sources, 138 chunks in 1 compressed JSONL shard(s); 4 soft-target oversize chunks retained intact, 2 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five chunk-hit floor: 25/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 89.3% | 89.3% | 89.3% | 0.662 | 78.6% |
| fielded_lexical | 75.0% | 75.0% | 75.0% | 0.653 | 50.0% |
| lexical_fusion | 85.7% | 85.7% | 85.7% | 0.690 | 71.4% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 50.0% | 37.5% | 25.0% | 0.389 | 25.0% |
| fielded_lexical | 62.5% | 43.8% | 25.0% | 0.607 | 25.0% |
| lexical_fusion | 62.5% | 43.8% | 25.0% | 0.601 | 25.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

Observed floors are regression diagnostics, not targets or release criteria. The public challenge set is small. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, actual abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.

Environment: Python 3.12 and PyYAML 6.0.3. Existing repository tests run independently; only synthetic fixtures and local preview/export checks, no real publication.
