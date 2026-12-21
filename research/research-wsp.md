# Weight-Space Programming (WSP) + best neural visualizer — research

Date: 2026-12-21. Target: `RefinedNeuro/RefinedToolCallV5-3b` (VibeThinker variant),
bf16, base `Qwen/Qwen2.5-3B` (arch qwen2, hidden 2048, 36 layers, intermediate 11008) [1].
Hardware: RTX 5080 16 GB + 2x Intel Arc Pro (B70/B65) on Linux (vLLM/XPU serving).

## TL;DR

- **WSP is not a method — it is a Nov 2026 concept.** Takehi et al. (MIT CSAIL),
  "Sparks of Weight-Space Programming" (Nov 2026), explicitly: "Weight-Space
  Programming is not a method. It is the name of an emerging concept: treating a
  network's weights as a program to be read and written" [2]. The agent was GPT-6
  "Astra", not an open model. No turnkey WSP library exists; artifacts are logs +
  replications [3]. Do not promise WSP as the primary edit path on a 3B model.
- **Practical stack for 3B bf16 on 16 GB:** LoRA/QLoRA (Unsloth) for capability
  edits; EasyEdit ROME/MEMIT for factual edits; MergeKit (task arithmetic/TIES/DARE)
  for merging LoRA deltas; nnsight + TransformerLens Bridge for inspection;
  SAELens only if SAEs needed; Neuronpedia only hosted (self-host = 5 services).
- **"Loom" is not a neural visualizer** — hits are bioinformatics / multi-agent tools [4].

## 1. What "Weight-Space Programming" means

### 1.1 Origin
- Takehi, Teoh, Zhang & Khattab (MIT CSAIL), Nov 2026, blog post (no arXiv paper)
  [2]: frontier LLMs "are surprisingly good at natively reading and writing neural
  network weights much like code, sometimes with tools such as a Python kernel and
  sometimes from the raw weights alone."
- Demos were tiny/sub-billion: 17,253-weight Breakout policy read from raw text;
  23,824-weight DDPM; 1.48M-weight Go MLP written from scratch in 336 lines Python
  (no forward passes); car-policy fix editing 3.5% of weights one-shot; largest:
  Qwen3.5-0.8B MATH-500 7.9% -> 48.1% editing 0.016% of weights via Python kernel,
  no training [2]. Logs: github.com/RikiyaT/lm_understand-logs; edited 0.8B:
  huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming [2].
- Authors flag limits: networks fitting in context only; failure to distinguish two
  models from weights alone (needed attention patterns) [2]. Follow-ups are
  replications/extensions (HF demo, robot policies, quantum circuits, CoreTab,
  JEPA) — none a general editor for 3B+ transformers [3][5][6][7].
- "Wisp" appears in secondary coverage [8]; no canonical wisp package found in
  primary sources — unverified, check lm_understand-logs first.

### 1.2 Adjacent, usable families

| Family | What it does | Practical on 3B? |
|---|---|---|
| ROME / MEMIT | Locate-then-edit closed-form MLP weight updates for factual recall; in EasyEdit [9]. | Yes — bf16 + batch 1; EasyEdit 7B table ~31-33 GB fp32-era, so expect ~10-14 GB [9]. |
| FT-L/FT-M, MEND, KN | One-layer gradient FT / hypernetwork / knowledge neurons. | Avoid full FT (optimizer ~48 GB); use LoRA. |
| Task arithmetic / merging | theta_base + alpha*(theta_task - theta_base); TIES/DARE. MergeKit implements TIES, DARE, DELLA [10]. | Yes — CPU or <=8 GB VRAM; RAM must hold checkpoints [11]. |
| Activation steering (CAA) | Contrastive mean-difference vectors added to residual stream at inference. nrimsky/CAA [12], IBM/activation-steering [13]. | Yes — cheapest, reversible, not persistent. |
| SAE steering | Train/apply SAEs, clamp/amplify features. SAELens [14]. | Research-grade; hours-days; Qwen2.5-3B SAE set may not exist. |
| Direct hand-editing (true WSP) | LLM reads/writes raw weight tensors. | Research-only >=0.8B; needs frontier reader + kernel sandbox + eval loop. No open editor. |

## 2. Leading visualizers / inspection tools

| Tool | Shows / does | License | Hardware / notes |
|---|---|---|---|
| **TransformerLens** (TransformerLensOrg) | HookedTransformer + TransformerBridge (4.0): 15,000+ models / 140+ families; hooks, patching, ablation [15]. | MIT (verify LICENSE at pin) | PyTorch; 3B bf16 inference ~6-8 GB. If Bridge entry for Qwen2.5-3B exists. |
| **nnsight** (ndif-team) | `with model.trace(...)`: read/edit any internal tensor in forward-pass order; HF/diffusers/vLLM wrappers; NDIF remote for big models [16]. | MIT [16] | `pip install nnsight`. Any nn.Module. Preferred when Bridge coverage missing. |
| **Neuronpedia** (hijohnnylin/neuronpedia) | Hosted SAE dashboards: activations, explanations, steering, graphs, Jacobian Lens, NLAs [17]. | MIT (LICENSE-MIT) [17] | Self-host = Next.js + Postgres + 4 inference services (5002-5005), one per model [17]. Use hosted for published SAEs. |
| **SAELens** (decoderesearch/SAELens) | Train/download/analyse SAEs; Neuronpedia dashboards via SAEDashboard [14]. | MIT [14] | GPU training; dashboards 30 min-hours [17]. Phase 2 only. |
| **SAE-Vis** (callummcdougall/sae_vis) | Feature dashboards feeding Neuronpedia [14]. | Check at pin. | Part of SAELens pipeline. |
| **EasyEdit steering** (zjunlp/EasyEdit) | Extract/apply steering vectors with ROME/MEMIT [9]. | MIT [9] | Reuse if already on EasyEdit. |
| **Loom** | Not a neural visualizer — bioinformatics workflow / multi-agent tools [4]. | — | Drop. |
| Others: openai/transformer-debugger, Circuit Tracer, Language Model SAEs. | — | — | Via EasyEdit/Neuronpedia integration points [9][17]. |

**Verdict:** inspection = **nnsight primary** + TransformerLens Bridge if coverage
exists. Visualizer = Neuronpedia hosted, or SAEDashboard locally. No single tool
both edits and visualizes.

## 3. Practicality on 3B bf16 (Qwen2.5-3B base)

- Weights bf16 ~6.2 GB; inference+activations on RTX 5080 16 GB comfortable.
- LoRA bf16 (Unsloth): 8B fits 19-22 GB bf16 LoRA / 5-6 GB QLoRA in published
  baselines, so 3B bf16 LoRA fits 16 GB at seq <=2048, batch 1-2 [18]. QLoRA safe default.
- EasyEdit ROME/MEMIT: author warns 7B needs 40 GB+ in default config [9] — fp32/
  large-batch default, not a 3B-bf16 floor. Smoke-test single edit first.
- MergeKit: no training; CPU merge of two 6 GB checkpoints needs ~24 GB RAM [10][11].
- Intel Arc B70/B65: vLLM XPU/SYCL serving proven, but PyTorch-XPU LoRA/editing
  training is not plug-and-play (custom builds, bf16 caveats) [19]. Train/edit on
  5080; Arc = inference/eval only. Never split training across the two Arc cards.
- True WSP: only demonstrated LLM-scale target was 0.8B with a frontier model [2].
  A 3B bf16 checkpoint (~6 GB) does not fit in a context window as raw text;
  WSP on it needs chunked kernel-mediated editing + eval feedback — a research
  project, not a pipeline.

## 4. Recommended stack (pin versions at install)

1. RTX 5080, Python 3.11+, PyTorch CUDA, transformers + accelerate + peft + trl.
2. Primary: Unsloth QLoRA/LoRA -> extract delta -> MergeKit [10]. (Axolotl/
   LLaMA-Factory unverified here.)
3. Factual edits: EasyEdit (MIT) [9], Python 3.9+, ROME (single) / MEMIT (batch), bf16, batch 1.
4. Merging: MergeKit `pip install -e .` [10]; linear/slerp/ties/dare_ties.
   **License LGPL-3.0** [10] — check redistribution obligations.
5. Inspection: `pip install nnsight` [16]; TransformerLens 4.x, confirm Qwen2.5-3B
   in supported_models.json [15].
6. Visualizer: Neuronpedia hosted; local only if a Qwen2.5-3B SAE set exists
   (check SAELens pretrained_saes.yaml) [14][17].
7. Eval: fixed held-out set + perplexity / task accuracy before/after every edit;
   log safetensors hashes.

## 5. First pipeline: edit -> apply -> inspect

1. SNAPSHOT: hash + copy base checkpoint; record config (36 layers, d=2048).
2. EDIT (one lane per run): (a) Unsloth QLoRA r=16 alpha=32 on q/k/v/o+gate/up/down;
   (b) EasyEdit MEMIT batch <=16 bf16, locality set 100 prompts;
   (c) MergeKit TIES of 2 LoRA task vectors, density 0.1.
   (True WSP hand-edit: single tensor only, with diff + eval gate.)
3. APPLY: merge adapter / edited checkpoint to new safetensors dir; reload from disk.
4. EVALUATE: base vs edited on target task, locality set, sanity (perplexity,
   tool-call format). Gate: target improves AND locality drop < 2 pts, else revert.
5. INSPECT: nnsight trace on 5 probe prompts; diff resid/MLP activations base vs
   edited at edited layers. Optional TransformerLens hooks; Neuronpedia if SAE exists.
6. RECORD: tensors touched, L2 norm of delta, eval table, activation-diff summary.

## 6. Risks

- **Hype:** no open WSP editor; source disclaims method status [2]. Budget WSP as
  spike, LoRA/EasyEdit as delivery path.
- **Silent capability loss:** ROME/MEMIT and LoRA degrade locality; gate on a
  locality set or edits rot the model.
- **License:** MergeKit LGPL-3.0 [10]; confirm RefinedNeuro card license before
  redistribution (upstream Qwen2.5-3B is Apache-2.0) [1].
- **Hardware:** no XPU training; no assumption EasyEdit fits or not — smoke-test.
- **Visualizer:** Neuronpedia self-host = 5 services [17]; SAELens training on 3B
  is multi-hour with no interpretability guarantee. Inspection != understanding.
- **Provenance (house rules):** edited checkpoints only from the open base;
  no creator-only provenance claims.

## Sources

1. https://huggingface.co/RefinedNeuro/RefinedToolCallV5-3b
2. https://rikiyat.github.io/blog/weight-space-programming/ (Takehi et al., Nov 2026)
3. https://github.com/RikiyaT/lm_understand-logs
4. https://github.com/StanfordBioinformatics/loom
5. https://papers.cool/arxiv/2611.26408
6. https://papers.cool/arxiv/2612.01168
7. https://www.alphaxiv.org/abs/2611.wsp-jepa.pdf
8. https://chanwit.medium.com/programming-model-weights-with-wisp-and-the-weight-space-programming-approach-fe43359de914
9. https://github.com/zjunlp/EasyEdit
10. https://github.com/arcee-ai/mergekit
11. https://www.promptquorum.com/prompt-bites/best-model-merging-tool-mergekit
12. https://github.com/nrimsky/CAA
13. https://github.com/IBM/activation-steering
14. https://github.com/decoderesearch/SAELens
15. https://github.com/TransformerLensOrg/TransformerLens
16. https://github.com/ndif-team/nnsight (arXiv 2407.14561)
17. https://github.com/hijohnnylin/neuronpedia
18. https://b3iq.org/blog/unsloth-and-lora-fine-tuning-on-owned-bare-metal-gpus
19. https://docs.vllm.ai/en/v0.12.0/api/vllm/platforms/xpu/
