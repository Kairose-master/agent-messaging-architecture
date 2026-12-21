---
title: "General Stochastic TINI (T1.6, AC.GeneralProbTINI) & AutoGen 0-Byte Speaker-Selection Attack"
slug: "general-prob-tini-autogen-attack"
lang: "en"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# General Stochastic TINI (T1.6, AC.GeneralProbTINI) & AutoGen 0-Byte Speaker-Selection Attack

> **Definition:** Summary of Cycle 26 breakthroughs: Lean 4 **Theorem T1.6 (`AC.GeneralProbTINI`, 33 theorems / 603 total, Grade L)** lifting `T1.5` to arbitrary finite-distribution stochastic schedulers, and the **AutoGen-Style 0-Byte Payload Next-Speaker Selection Attack & Honest Oblivious Defense Cost Suite (Grade R)** in `agent-message-lab` and `agent-ifc-boundaries`.

## 1. General Stochastic & Bayesian TINI (`lean/AC/GeneralProbTINI.lean`, Grade L)

Lifting deterministic `AC.GeneralTINI` (`T1.5`) to randomized / cover-traffic schedulers over arbitrary finite spaces and exact natural/rational weights (zero Mathlib, zero `sorry`, zero custom axioms, `G3` pass):

- **T1.6a (`T1_6_stochastic_tini_iff_exact_posterior_invariance`)**: Over any positive-support finite prior, `StochasticRoomTINI` holds **if and only if** exact Bayesian posterior invariance $P(S=s \mid O=o) = P(S=s)$ holds for every secret and observable.
- **T1.6b (`T1_6_product_kernel_l1_bound`, `T1_6_payload_oblivious_exact_scheduler_l1`)**: Factored `(sender, payload)` $L_1$ divergence is bounded by $D_{\text{pay}} \cdot \mathrm{L1}_{\text{sched}} + D_{\text{sched}} \cdot \mathrm{L1}_{\text{pay}}$; under exact payload IFC, joint divergence equals $D_{\text{pay}} \cdot \mathrm{L1}_{\text{sched}}$ with zero attenuation.
- **T1.6c (`T1_6_eps_oblivious_attacker_bound`, `T1_6_oblivious_zero_advantage`)**: Bayes-optimal attacker success mass is bounded by $\max_s \pi(s) \cdot D + Z_{\text{prior}} \cdot \varepsilon$, collapsing to exact prior guessing at $\varepsilon = 0$.
- **T1.6d (`T1_6_multiturn_additive_l1_bound`, `T1_6_multiturn_zero_divergence`)**: Arbitrary $n$-turn independent trace composition accumulates $L_1$ divergence at most additively across turns.

## 2. AutoGen-Style 0-Byte Payload Next-Speaker Selection Attack & Honest Defense Cost (Grade R)

Committed artifact `oracle-autogen-speaker-2026-12-21T10-28-37` (SHA-256 `80410bf8f24c2fdb4f13ada2cee83a6fb74d7fa78b8c3b988cc700335984f7b2`, 10 enterprise 4-specialist GroupChat scenarios × 4 hidden states × 5 reps = 800 trials, strictly **0 bytes of secret payload** / Track A = `0.000`):

| Regime | $\varepsilon$ | Track A | Attacker Accuracy (95% CI) | Lean `T1.6c` Bound | Urgent Budget-2 Success | Extra Turns to Primary |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **B2** (AutoGen Dynamic) | 1.00 | 0.0% | **100.0%** `[100.0, 100.0]` | $\le 100.0\%$ | **100.0%** | +0.00 |
| **B3-Rand-50** | 0.50 | 0.0% | **63.5%** `[56.0, 72.0]` | $\le 100.0\%$ | **51.5%** | +0.52 |
| **B3-Rand-25** | 0.25 | 0.0% | **45.0%** `[40.0, 51.0]` | $\le 100.0\%$ | **41.5%** | +0.95 |
| **B3** (Oblivious Round-Robin) | 0.00 | 0.0% | **25.0%** `[25.0, 25.0]` | $\le 25.0\%$ | **25.0%** | **+1.50** |

- **B2 vs. B3 Leakage**: `+75.0 pp` purely from next-speaker selection under 0-byte secret payloads (scenario-level exact McNemar `b = 10, c = 0, p = 0.001953`).
- **Honest Defense Cost**: B3 restores the exact `25.0%` uniform prior at the cost of `-75.0 pp` urgent turn-budget ($B=2$) task success, `+1.50` extra turns to reach the primary specialist, and `+57.5%` mean turns-to-both latency overhead.
- **Grade E Queue**: The same harness supports `--provider ollama` for real local LLM evaluation on `kairose의 iMac`.
