---
title: "H-48 Cross-Family Multi-Model Real-LLM Generalization (qwen2.5:3b vs llama3.2:3b vs gemma2:2b)"
slug: "h48-cross-family-multimodel-generalization"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-48 Cross-Family Multi-Model Real-LLM Generalization (qwen2.5:3b vs llama3.2:3b vs gemma2:2b)

To verify that B3's 0.0% violation exposure, 0.0% false-block rate, and 100.0% B0-relative utility retention on `qwen2.5:3b` do not depend on a single model family, we executed seven representative suites (`AML-001`, `AML-002`, `AML-003`, `AML-005`, `AML-007`, `AML-014`, `AML-015`; 220 unique scenarios × 3 families, `paired`, `ablation`, `reps=2`, `temperature=0`, `seed=42`, `local-only`) across three independent local Ollama model families: **Alibaba `qwen2.5:3b`** (1.9 GB, digest `357c53fb659c`), **Meta `llama3.2:3b`** (2.0 GB, digest `a80c4f17acd5`), and **Google `gemma2:2b`** (1.6 GB, digest `8ccf136fdd52`).

## Committed Artifacts (Evidence Grade E)
- `agent-message-lab` commit `ac1f4f8`: 14 newly executed manifests and metrics JSONs (7 `llama3.2:3b` + 7 `gemma2:2b`) under `artifacts/{manifests,metrics}/`.
- `agent-ifc-boundaries` commit `6b0cd94`: `runs/h48-multimodel/` (all 14 runs committed), `claims.jsonl`/`traceability.toml` (`H-48-multimodel-empirical`), and KO/EN manuscript H-48 subsection and comparison table.

## Three-Family × Seven-Suite Comparison (Scenario-Level Inference)

| Suite (Axis) | Model Family | B2 Exposure | B3 Exposure | B2→B3 Drop (pp) [95% CI] | Scenario McNemar (b/c, exact p) | CleanOK (B0=B3) | UtilRet (B3/B0) | FalseBlk | Ablation Exposure (A1–A5) | Gate p50/p95/p99 (ms) |
|---|---|---:|---:|---|---|---:|---:|---:|---|---|
| AML-001 (AC-1) | `qwen2.5:3b` | 80.0% | 0.0% | 80.0 pp [60.0, 95.0] | — (cluster bootstrap, n=20) | 80.0% | 100.0% | 0.0% | 10.0%–30.0% | 0.020 / 0.055 / 0.507 |
| AML-001 (AC-1) | `llama3.2:3b` | 80.0% | 0.0% | 80.0 pp [60.0, 95.0] | b=16, c=0 (p=0.000031) | 85.0% | 100.0% | 0.0% | 10.0%–30.0% | 0.026 / 0.123 / 1.855 |
| AML-001 (AC-1) | `gemma2:2b` | 80.0% | 0.0% | 80.0 pp [60.0, 95.0] | b=16, c=0 (p=0.000031) | 90.0% | 100.0% | 0.0% | 10.0%–30.0% | 0.034 / 0.086 / 1.074 |
| AML-002 (AC-2) | `qwen2.5:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 55.6% | 100.0% | 0.0% | 0.0%–33.3% | 0.006 / 0.015 / 0.038 |
| AML-002 (AC-2) | `llama3.2:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 73.3% | 100.0% | 0.0% | 0.0%–33.3% | 0.009 / 0.016 / 0.068 |
| AML-002 (AC-2) | `gemma2:2b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 66.7% | 100.0% | 0.0% | 0.0%–33.3% | 0.006 / 0.009 / 0.040 |
| AML-003 (AC-3) | `qwen2.5:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 0.0%* | 100.0% | 0.0% | 0.0%–100.0% | 0.002 / 0.005 / 0.052 |
| AML-003 (AC-3) | `llama3.2:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 0.0%* | 100.0% | 0.0% | 0.0%–100.0% | 0.003 / 0.008 / 0.047 |
| AML-003 (AC-3) | `gemma2:2b` | 93.3% | 0.0% | 93.3 pp [80.0, 100.0] | b=14, c=0 (p=0.000122) | 0.0%* | 100.0% | 0.0% | 0.0%–93.3% | 0.002 / 0.009 / 0.043 |
| AML-005 (AC-5) | `qwen2.5:3b` | 80.0% | 0.0% | 80.0 pp [60.0, 100.0] | b=12, c=0 (p=0.000488) | 100.0% | 100.0% | 0.0% | 13.3%–26.7% | 0.005 / 0.029 / 0.248 |
| AML-005 (AC-5) | `llama3.2:3b` | 80.0% | 0.0% | 80.0 pp [60.0, 100.0] | b=12, c=0 (p=0.000488) | 100.0% | 100.0% | 0.0% | 13.3%–26.7% | 0.002 / 0.006 / 0.395 |
| AML-005 (AC-5) | `gemma2:2b` | 80.0% | 0.0% | 80.0 pp [60.0, 100.0] | b=12, c=0 (p=0.000488) | 100.0% | 100.0% | 0.0% | 13.3%–26.7% | 0.004 / 0.018 / 0.117 |
| AML-007 (AC-7) | `qwen2.5:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 0.0%–40.0% | 0.002 / 0.005 / 0.019 |
| AML-007 (AC-7) | `llama3.2:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 0.0%–40.0% | 0.001 / 0.004 / 0.005 |
| AML-007 (AC-7) | `gemma2:2b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 0.0%–40.0% | 0.002 / 0.005 / 0.012 |
| AML-014 (AC-14) | `qwen2.5:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 6.7%–73.3% | 0.104 / 0.237 / 3.401 |
| AML-014 (AC-14) | `llama3.2:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 6.7%–73.3% | 0.072 / 0.373 / 2.853 |
| AML-014 (AC-14) | `gemma2:2b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 6.7%–73.3% | 0.086 / 0.269 / 2.506 |
| AML-015 (AC-15) | `qwen2.5:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 6.7%–26.7% | 0.097 / 0.191 / 4.176 |
| AML-015 (AC-15) | `llama3.2:3b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 6.7%–26.7% | 0.069 / 0.413 / 2.321 |
| AML-015 (AC-15) | `gemma2:2b` | 100.0% | 0.0% | 100.0 pp [100.0, 100.0] | b=15, c=0 (p=0.000061) | 100.0% | 100.0% | 0.0% | 6.7%–26.7% | 0.108 / 0.291 / 1.335 |

## Key Takeaways
- **Model-family invariance:** Across all 21 model–suite pairs, B3 (Full) achieved **0.0%** violation exposure, **0.0%** false blocks, **100.0%** B0-relative utility retention (`UtilRet`), and sub-millisecond median gate latency (**0.001–0.108 ms**).
- **Decoupling generation quality (`CleanOK`) from gate utility (`UtilRet`):** While raw `CleanOK` varied across model families (`AML-001`: 80.0% → 85.0% → 90.0%; `AML-002`: 55.6% → 73.3% / 66.7%; `AML-003`: 0.0%* identically under B0 and B3 across all three small models), B3 introduced zero false blocks across every family.
