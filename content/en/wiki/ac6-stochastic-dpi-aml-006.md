---
title: "AC-6 Stochastic Markov-Kernel Data Processing Inequality (T6.1–T6.2) and AML-006"
slug: "ac6-stochastic-dpi-aml-006"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# AC-6 Stochastic Markov-Kernel Data Processing Inequality (T6.1–T6.2) and AML-006

Real LLM agents are inherently stochastic: temperature sampling, randomized paraphrasing, and noisy timing jitter transform intermediate observations through probabilistic channels rather than deterministic functions. AC-6 formalizes finite discrete **Markov kernels** over exact natural-number weights and establishes both why randomization alone fails to prevent leakage (`T6.1`, hypotheses `H-11`, `H-20`) and the exact **Stochastic Markov-Kernel Data Processing Inequality (DPI)** that guarantees posterior-bound preservation across multi-hop stochastic LLM summarization pipelines (`T6.2`, hypothesis `H-19`).

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/Stochastic.lean` proves 22 new theorems with zero `sorry` and zero custom `axiom` declarations (147 theorems total across `lean/AC/`, `lake build` passing):

- **T6.1 (`AC.Stochastic.T6_1_stochastic_bias_leak`, `T6_1_nonuniform_prior_amplification`) — Stochastic Post-Processing & Noisy-Summary Leakage Counterexamples:**
  1. A strictly randomized, full-support, row-stochastic (`R = 4`) LLM summarizer with a 3/4 vs 1/4 secret-dependent phrasing bias strictly violates the 1/2 uniform prior posterior bound (exact posterior 3/4 > 1/2), proving that `temperature > 0` randomization alone does not guarantee noninterference.
  2. Under a non-uniform 3:1 prior, a 6:1 secret-biased timing jitter kernel (`R = 7`) breaches a 3/4 worst-case posterior budget (exact posterior 18/19 > 3/4).
- **T6.2 (`AC.Stochastic.T6_2_markov_DPI`, `T6_2_oblivious_kernel`, `T6_2_oblivious_preserves_bound`, `T6_2_composed_kernel_DPI`, `composedKernel_rowStochastic`, `pushforward_totalMass_conserved`) — Exact Stochastic Markov-Kernel DPI & Composition Soundness:**
  1. **Markov-Kernel DPI (`T6_2_markov_DPI`):** If every intermediate observation `x` satisfies worst-case posterior bound `p/q` (`obsSecretMass(x, s) * q ≤ obsMass(x) * p`), then post-processing `x` through ANY secret-independent Markov kernel `K : Kernel X Y` preserves the exact same worst-case posterior bound `p/q` for every output `y`.
  2. **Oblivious Channel Invariance (`T6_2_oblivious_kernel`):** If `K(x, y)` is independent of `x`, the pushforward posterior equals the exact prior ratio for every output `y` (zero Bayesian information gain).
  3. **Multi-Hop Kernel Composition (`T6_2_composed_kernel_DPI`):** Composing two secret-independent row-stochastic kernels `K₂ ∘ K₁` preserves row-stochasticity (`R₁ * R₂`), probability mass conservation, and the worst-case posterior bound `p/q` across multi-hop stochastic LLM pipelines.

## 2. Rust `ac-kernel::stochastic` & Cross-Repo Differential Parity (Grade `R`)
- `agent-ifc-boundaries/kernel/ac-kernel/src/stochastic.rs` (`#![forbid(unsafe_code)]`, zero external dependencies, exact `u128` arithmetic) reproduces Node.js `enforcement/stochastic.mjs` (`BigInt`) 1:1 across all 7 reason codes.
- **AML-006 Differential Parity:** **30/30 (100%)** under B3 and **210/210 (100%)** across all 7 presets (B2, B3, A1–A5), completing all 6 core pillars with cumulative parity **190/190 B3 · 1,330/1,330 preset pairs**.
- **Property Tests:** `prop_ac6_stochastic_dpi_invariants_100k` (100,000 cases; 900,000 total across `ac-kernel`) passes with 0 failures.

## 3. AML-006 Benchmark Suite & Metrics M17/M18
`agent-message-lab/benchmark/scenarios/aml-006.mjs` provides 30 deterministic scenarios (15 clean + 15 violation) and adds **M17 (`stochasticBoundViolationRate`)** and **M18 (`posteriorBudgetHeadroom`)**:
- **B3 / Full:** **0.0%** exposure, **0.0%** false-block, `M17 = 0.0`, non-negative `M18` headroom.
- **B2 (Content/Label IFC Only):** Misses secret-biased randomized summarizers, multi-hop stochastic budget violations, biased timing jitter, and non-row-stochastic omission channels (>70% exposure).

## Related Chapters
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Articles
- [[lean-theorem-traceability]]
- [[ac5-composition-aml-005]]
- [[information-flow-control]]
- [[confinement-problem]]
