# Retrieval baseline — AI-Accessibility-Maturity-Model

Source pin: `5085e649e609b33255693a566f8beac6e8448e02`. 18 selected sources, 147 chunks in 1 compressed JSONL shard(s); 6 soft-target oversize chunks retained intact, 2 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five chunk-hit floor: 25/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 89.3% | 89.3% | 89.3% | 0.661 | 78.6% |
| fielded_lexical | 78.6% | 78.6% | 78.6% | 0.635 | 57.1% |
| lexical_fusion | 85.7% | 85.7% | 85.7% | 0.691 | 71.4% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 50.0% | 37.5% | 25.0% | 0.375 | 25.0% |
| fielded_lexical | 62.5% | 43.8% | 25.0% | 0.582 | 25.0% |
| lexical_fusion | 62.5% | 50.0% | 37.5% | 0.572 | 25.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

Phase 1 regression note: unchanged v2 development floors are not met for mean reciprocal rank (BM25 0.661310 versus 0.661706; fielded lexical 0.635218 versus 0.652523). Fusion meets all development floors. All three retain or improve complete@5; challenge fusion complete@5 improves from 25% to 37.5%. V1 holdback is 4/8 at top five. Do not lower thresholds or treat these changes as validated retrieval improvements. Review ranking and metadata separately before promoting the refreshed pack.

Observed floors are regression diagnostics, not targets or release criteria. The public challenge set is small. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, actual abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.

Environment: Python 3.12 and PyYAML 6.0.3. Existing repository tests run independently; only synthetic fixtures and local preview/export checks, no real publication.
