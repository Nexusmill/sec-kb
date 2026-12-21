# JEPA research for the security tiger-team program (research-jepa.md)

Source: research session ses_d6638c1c0ffeLHRkhrXIw6Ur50 (B70 seat), 2026-12-21.
Note: the session could not write this file itself (forced-comm enforcement engine unreachable, fail-closed);
the parent wrote it from the session's final answer.

**Summary — JEPA for the tiger-team RSI program**
- JEPA predicts masked/future *embeddings*, not pixels/tokens: context encoder + predictor -> target encoder
  (EMA/stop-grad). Proven in vision/video only: I-JEPA (2023), V-JEPA (2024), V-JEPA 2 (2025, >1M hrs video),
  V-JEPA 2.1 (2026), LeJEPA/SIGReg (2025-11, removes predictor/teacher heuristics).
- (a) Code world models: **no JEPA paper found**. Best code world-model evidence is non-JEPA: CWM (32B,
  interpreter trajectories) and ANTE (belief verified by real execution; Qwen3-32B SWE-bench 25.0 -> 57.2%).
  One controlled JEPA test on verifiable discrete states (Lean, 2026-09) ranked transitions best but
  **solved fewer theorems** (282 vs 308) — one-step latent prediction != long-horizon planning.
- (b) 3B LoRA: LLM-JEPA (Huang/LeCun/Balestriero) adds a JEPA loss on text<->code *paired views* to the
  generative loss; LoRA gains at every rank, rank-512 matched full FT on one task, cost ~2x (1.25x with
  loss-dropout 0.75). Pure text JEPA collapses (conditional-mean problem) — keep generative loss.
  **JEPA is not WSP**: no weight-edit mechanism exists.
- (c) Fuzzing/coverage: **no JEPA paper found**; latent prediction error is a confounded anomaly score
  (repeating a frame can score higher than the original). Coverage (NeuZZ/FOX lineage) remains ground truth.
- (d) OSS: vjepa2 + le-wm are Context7-indexed; LeWM (~15M, single GPU, hours) and EB-JEPA fit the 5080;
  V-JEPA 2 pretraining does not. DeepCode-JEPA is an unverified mirror, no arXiv.
- Verdict: no JEPA in the production path; at most one gated LLM-JEPA LoRA spike under P2.

Sources:
- https://arxiv.org/abs/2301.08243
- https://arxiv.org/abs/2506.09985
- https://arxiv.org/abs/2511.08544
- https://arxiv.org/abs/2509.14252
- https://arxiv.org/abs/2609.32908
- https://arxiv.org/abs/2603.19312
- https://arxiv.org/abs/2610.15368
- https://github.com/facebookresearch/vjepa2
- https://github.com/rbalestr-lab/llm-jepa
- https://3-ml.github.io/jepa-surprise/
