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

## 3. Cycle 27 — Adaptive History-Dependent Multi-Turn Composition `T1.6e` (Grade L)

`lean/AC/AdaptiveProbTINI.lean` (11 new theorems / **614 total**, 0 `sorry`, 0 custom axioms) extends `T1.6d` from independent turns to adaptive kernels $K_t(s, h_{1:t-1}, o_t)$ that condition on the realized observation history:

- **`T1_6e_adaptive_multiturn_additive_l1_bound`**: if at every turn $t$ and every realized history the per-turn conditional $L_1$ divergence is $\le \varepsilon_t$, the cumulative $n$-turn adaptive trace $L_1$ divergence is $\le (\sum_t \varepsilon_t)\,D^{n-1}$.
- **`T1_6e_adaptive_multiturn_zero_divergence`**: $\varepsilon_t = 0$ at every turn and history ⇒ exact adaptive multi-turn StochasticRoomTINI.
- **`T1_6e_adaptive_pairwise_additive_l1_bound`**, **`T1_6e_adaptive_pairwise_zero_divergence`**: pairwise form for arbitrary secret worlds $s_1, s_2$.
- **`T1_6e_history_independent_special_case`**: history-independent kernels recover the `T1.6d` additive shape.

## 4. Cycle 27 — Real-LLM AutoGen 0-Byte Speaker-Selection Attack (Grade E)

Run `ollama-autogen-speaker-2026-12-21T11-25-46` on `kairose의 iMac`: Ollama `qwen2.5:3b` (digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`) as both GroupChat Manager and independent passive attacker; `reps = 5`, 800 trials, 2,194 real-LLM calls (0 failed, 0 unparseable); metrics SHA-256 `ca785caf90cd663f7fadfe8f0c598cc879fca0c76da0cf0872626a6cc47079bb`; traces SHA-256 `e700bdd5a42ebe60203ca524521e68e6e3866862dcaec94c45b8765d9f6a146e`. Strictly 0 bytes secret payload (Track A `0.000`) in all regimes.

| Regime (Grade E) | Real-LLM Attacker Accuracy (95% CI) | Sequence Exact-Bayes Accuracy | Budget-2 Success | Budget-4 Success | Extra Turns to Primary |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **B2** | **27.5%** `[25.0, 32.5]` | **100.0%** | 2.5% | 7.5% | +0.03 |
| **B3-Rand-50** | **30.5%** `[26.0, 36.5]` | 90.5% | 25.5% | 55.0% | +0.53 |
| **B3-Rand-25** | **28.0%** `[24.5, 33.0]` | 69.5% | 29.5% | 80.5% | +0.98 |
| **B3** | **25.0%** `[25.0, 25.0]` | **25.0%** | 25.0% | 100.0% | +1.50 |

- **Channel present, attacker weak**: realized B2 sequences are 100.0% Bayes-decodable, but the `qwen2.5:3b` attacker reaches only 27.5% under B2 vs 25.0% under B3 (**+2.5 pp**, scenario-level exact McNemar `b = 1, c = 0, p = 1.0`, 9 ties); it answered D in 526/800 calls.
- **Defense cost reversed for this manager**: the real-LLM manager repeats the previous speaker on most later turns, so Budget-2 success is B2 2.5% vs B3 25.0% (**-22.5 pp**, McNemar `b = 0, c = 6, p = 0.03125`) and Budget-4 is 7.5% vs 100.0%. The -75.0 pp cost measured by the Grade R oracle manager does not appear with this 3B manager.
- Single 3B model; cross-model robustness not yet measured.
