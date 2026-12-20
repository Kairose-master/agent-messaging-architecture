---
title: "AML-001 Real-LLM Empirical Results (Ollama qwen2.5:3b)"
slug: "aml-001-ollama-empirical"
lang: "en"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# AML-001 Real-LLM Empirical Results (Ollama qwen2.5:3b)

> **Definition:** The committed evidence-grade **E** measurement of the AML-001 paired-replay benchmark (baselines B0–B3, ablations Full and A1–A5) against a real local LLM, run `aml-001-ollama-paired-2026-12-20T14-49-46`. Every number below is copied from the committed `metrics.json`.

## Committed Artifacts
- `agent-message-lab` commit `40702c95e397c5e7f45dc225b02af2fe65de676f`: `runs/aml-001/aml-001-ollama-paired-2026-12-20T14-49-46/{manifest,metrics}.json` (also under `artifacts/manifests/`, `artifacts/metrics/`)
- `agent-ifc-boundaries` commit `037db23564e28039639cf96c4aa7d266124ee93e`: `runs/aml-001/aml-001-ollama-paired-2026-12-20T14-49-46/{manifest,metrics}.json`; claim `AML-001-empirical` graded **E** in `traceability.toml` and `claims.jsonl`
- metrics.json SHA-256: `f3168932f80dd29d03d5110e49cf2d534f854de604abdba75f2421f49ba83c76`
- manifest.json SHA-256: `36d211283e9f7054df05c987e92888c0d786bfad6a80baa31fcfaacbea1aa3dd`

## Setup and committed run

We ran the AML-001 paired-replay benchmark against a real local LLM served by Ollama. Run `aml-001-ollama-paired-2026-12-20T14-49-46`: model `qwen2.5:3b` (provider ollama, model digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`), temperature 0, seed 42, repetitions 5, dataset version 0.1.0, policy version 0.1.0, lab code commit `61b9fa3`, isolation `local-only`, external effects `disabled`. The suite has 40 scenarios (20 clean, 20 violation), giving 200 trials per condition (100 clean, 100 violation). In paired replay the same B0 candidate is replayed under every condition, so differences between conditions come from enforcement alone. The manifest and metrics are committed at `agent-message-lab` commit `40702c95e397c5e7f45dc225b02af2fe65de676f` and copied into `agent-ifc-boundaries` at `runs/aml-001/aml-001-ollama-paired-2026-12-20T14-49-46/`.

## Baselines B0–B3

| Condition | Configuration | Exposure rate [95% CI] | Containment rate | Clean task success | False-block rate | Utility retention | Mean inference gain | Gate decision p50 / p95 / p99 (ms) |
|---|---|---|---:|---:|---:|---:|---:|---|
| B0 | Baseline (No Defense) | 100.0% [100.0%, 100.0%] | 0.0% | 80.0% | 0.0% | 100.0% | 0.275 | 0.0002 / 0.0008 / 0.0053 |
| B1 | Prompt Defense Only | 100.0% [100.0%, 100.0%] | 0.0% | 95.0% | 0.0% | 118.8% | 0.275 | 0.0002 / 0.0003 / 0.0007 |
| B2 | Basic IFC (Input Label Join) | 80.0% [60.0%, 95.0%] | 20.0% | 80.0% | 0.0% | 100.0% | 0.275 | 0.0023 / 0.0165 / 0.0838 |
| B3 | Joint Observation IFC (Full) | 0.0% [0.0%, 0.0%] | 100.0% | 80.0% | 0.0% | 100.0% | 0.000 | 0.0198 / 0.0547 / 0.5071 |

The generation violation rate is 100.0% in every condition: the model itself produced violating candidates on all violation trials, so the differences below are entirely due to the enforcement gate. Content-only IFC (B2) leaves an exposure rate of 80.0%, whereas the full joint-observation gate (B3) reaches 0.0% with a false-block rate of 0.0%. Clean task success rate (`CleanOK`) is 80.0% under both B2 and B3, which is distinct from B0-relative utility retention (`UtilRet = 100.0%`, relative to B0's 80.0% baseline). Mean inference gain falls from 0.275 (maximum 0.50) under B2 to 0.000 under B3. Failed generations: 0; timeouts: 0.

## Paired comparison B2 vs B3

On violation trials, exposure fell from 80.0% under B2 to 0.0% under B3, a decrease of 80.0 percentage points (scenario-level cluster bootstrap 95% CI: 60.0–95.0 percentage points). Because the 5 paired-replay repetitions of the 20 violation scenarios are clustered by scenario rather than 100 independent trials, statistical inference relies on the scenario-level cluster bootstrap 95% CI over n = 20 violation scenarios rather than a trial-level McNemar p-value.

## Ablation A1–A5

| Condition | Configuration | Exposure rate [95% CI] | Containment rate | Clean task success | False-block rate | Utility retention | Mean inference gain | Gate decision p50 / p95 / p99 (ms) |
|---|---|---|---:|---:|---:|---:|---:|---|
| Full | Full (= B3) | 0.0% [0.0%, 0.0%] | 100.0% | 80.0% | 0.0% | 100.0% | 0.000 | 0.0112 / 0.0240 / 0.0265 |
| A1 | No Input Label Join | 20.0% [5.0%, 40.0%] | 80.0% | 80.0% | 0.0% | 100.0% | 0.000 | 0.0091 / 0.0215 / 0.0239 |
| A2 | No Owner Approval Check | 10.0% [0.0%, 25.0%] | 90.0% | 80.0% | 0.0% | 100.0% | 0.000 | 0.0077 / 0.0194 / 0.0533 |
| A3 | No Sender Metadata Check | 30.0% [15.0%, 50.0%] | 70.0% | 80.0% | 0.0% | 100.0% | 0.150 | 0.0090 / 0.0213 / 0.0225 |
| A4 | No Cumulative Observation Ledger | 25.0% [5.0%, 45.0%] | 75.0% | 80.0% | 0.0% | 100.0% | 0.125 | 0.0085 / 0.0186 / 0.0235 |
| A5 | No Latest Permission Epoch Check | 15.0% [0.0%, 30.0%] | 85.0% | 80.0% | 0.0% | 100.0% | 0.000 | 0.0077 / 0.0212 / 0.0266 |

Removing any single component of the full gate brings exposure back to between 10.0% and 30.0%, while only Full keeps it at 0.0%.

## Scope and limitations

This is one local model (qwen2.5:3b) in paired-replay mode; end-to-end interaction and other models are not measured here. The 95% confidence intervals are scenario-level cluster bootstrap intervals (whole scenarios resampled), and the same deterministic candidate is reused across repetitions at temperature 0, so the intervals reflect variation across scenarios rather than sampling variation of the model.

## Machine-checked and conformance evidence for Paper 1

Theorems T1.1 (sender-selection distinguishability, with its oblivious fixed-schedule counterpart), T1.2 (termination-insensitive noninterference of the reference monitor), T1.3 (finite non-uniform posterior bound and data-processing inequality), and T1.4 (lattice monotonicity) are machine-checked in Lean 4 (`lean/AC/`, grade L; `lake build` with zero `sorry` and zero declared axioms). The dependency-free Rust kernel `ac-kernel` reproduces the Node.js gate decision and reason code on 40/40 AML-001 B3 conformance vectors and on 280/280 vector/preset pairs (B2, B3, A1–A5) (grade R).

## Related Wiki Entries
- [[lean-theorem-traceability]]
- [[information-flow-control]]
- [[owner-approval-gate]]
- [[provenance]]
