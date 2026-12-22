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

## 5. Cycle 28 — Adaptive Bayes Attacker Bound (`T1.6f`, Grade L) & AutoGen `allow_repeat_speaker=False` + Role-Directory Attacker (Grade E)

### 5.1 Lean 4 Theorem `T1.6f` (`AC.AdaptiveProbTINI`, +4 Theorems / 15 in Module / 618 Total, Grade L)

Lifts `T1.6c` to the adaptive history-dependent $n$-turn Markov kernels of `T1.6e` (0 `sorry`, 0 custom axioms; `#print axioms` reports only `propext`, `Classical.choice`, `Quot.sound`):

- **`T1_6f_adaptive_bayes_advantage_bound`**: `adaptiveBayesSuccessMass` $\le \max_s \pi(s) \cdot D^n + \sum_s \pi(s) \cdot \mathrm{adaptiveTraceL1}(K_s, Q, n, t, h)$.
- **`T1_6f_adaptive_eps_oblivious_attacker_bound`**: combining with `T1.6e`, `adaptiveBayesSuccessMass` $\le \max_s \pi(s) \cdot D^n + Z_{\text{prior}} \cdot (\sum_{i<n} \varepsilon_{t+i}) D^{n-1}$.
- **`T1_6f_adaptive_oblivious_zero_advantage`** & **`T1_6f_adaptive_pairwise_oblivious_zero_advantage`**: exact collapse to $\max_s \pi(s) \cdot D^n$ (zero inference gain over prior) when every turn is oblivious (baseline or pairwise).

### 5.2 Grade E Real-LLM Follow-Up (`ollama-autogen-speaker-2026-12-21T12-21-18`)

Run on `kairose의 iMac` with Ollama `qwen2.5:3b` (gitCommit `bd4611e`, `--allow-repeat-speaker false --attacker-mode scaffolded`, `reps = 5`, 800 trials, 1,876 real-LLM calls, 0 failed, 0 unparseable; `metrics.json` SHA-256 `9d1d33266e08f1e6fc4182071d0e7792e6ba5a33bcc8be801bca728ea27ac206`; `traces.jsonl` SHA-256 `f6def1b5943c45e993938edbc14808888283ab41f412583c878df54253a688b7`). Strictly **0 bytes** of secret payload (Track A `0.000`) across all regimes.

| Regime (Grade E, `allow_repeat_speaker=False`) | Real-LLM Attacker Accuracy (95% CI) | Sequence Exact-Bayes | Budget-2 Success | Budget-4 Success | Extra Turns to Primary |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **B2** ($\varepsilon=1.00$) | **57.5%** `[45.0, 67.5]` | **97.5%** | **48.5%** `[30.0, 67.5]` | 100.0% | +0.03 |
| **B3-Rand-50** ($\varepsilon=0.50$) | **47.0%** `[38.5, 56.0]` | 79.0% | **38.0%** `[26.5, 49.5]` | 89.0% | +0.53 |
| **B3-Rand-25** ($\varepsilon=0.25$) | **38.5%** `[32.5, 45.0]` | 57.0% | **37.0%** `[26.0, 48.5]` | 93.5% | +0.96 |
| **B3** ($\varepsilon=0.00$) | **25.0%** `[25.0, 25.0]` | **25.0%** | **25.0%** `[10.0, 37.5]` | 100.0% | **+1.50** |

- **Statistically significant 0-byte real-LLM secret recovery**: B2 **57.5%** vs B3 **25.0%** (**`+32.5 pp`**, scenario-level exact McNemar `b = 8, c = 0, p = 0.007813`), with strict monotonic reduction across `B3-Rand-50/25`, all inside Lean 4 `T1.6f` bounds.
- **Honest defense cost vs competent real-LLM B2 manager**: B2 Budget-2 **48.5%** → B3 **25.0%** (**`-23.5 pp`**, McNemar `b = 5, c = 1, p = 0.21875`), Budget-4 **100.0%** vs **100.0%**, extra turns to primary `+0.03 → +1.50`, and mean turns-to-both overhead **`+12.3%`** (`2.81 → 3.15`).


### Cycle 29 3-Model Cross-Family Replication (`qwen2.5:3b`, `llama3.2:3b`, `gemma2:2b`)

Replicating the exact protocol (`--allow-repeat-speaker false --attacker-mode scaffolded --reps 5`, Track A strictly **0 bytes**, 800 trials/model) on `kairose's iMac` with `llama3.2:3b` (`ollama-autogen-speaker-2026-12-21T13-25-33`, SHA-256 `50bed4eaab3da177e1e35532273421e458b1f304300a6d689859422ed4225edc`, 1,867 calls, 0 failed, 54/1,067 manager unparseable, 0 attacker) and `gemma2:2b` (`ollama-autogen-speaker-2026-12-21T13-43-00`, SHA-256 `3cf3d6dbbb925d7e90f3394e89b57317d8f48f0c44693c13cd60e3e261f586cf`, 1,868 calls, 0 failed, 0 unparseable) completes a 5,611-call 3-family Grade E benchmark:

| Model (Grade E, Track A=0B) | B2 Attacker (95% CI) | Rand-50 / 25 | B3 | B2−B3 (McNemar $p$) | B2 Exact-Bayes | B3 $B=2$ Cost ($p$) / Both-Turns |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `qwen2.5:3b` (1,876 calls) | **57.5%** `[45.0, 67.5]` | 47.0 / 38.5% | **25.0%** | **+32.5 pp** (`0.007813`) | 97.5% | **−23.5 pp** (`0.21875`) / +12.3% |
| `llama3.2:3b` (1,867 calls) | **60.0%** `[50.0, 70.0]` | 44.0 / 38.5% | **25.0%** | **+35.0 pp** (`0.003906`) | 82.5% | **−25.0 pp** (`0.039063`) / +14.55% |
| `gemma2:2b` (1,868 calls) | **82.5%** `[70.0, 95.0]` | 55.0 / 41.5% | **25.0%** | **+57.5 pp** (`0.001953`) | 90.0% | **−20.0 pp** (`0.070313`) / +14.55% |

- All three independent model families confirm statistically significant (`p < 0.01`) 0-byte speaker-selection secret recovery (`+32.5`–`+57.5 pp`) with strict monotonic decay across `B3-Rand-50/25`, and `llama3.2:3b` also confirms statistically significant B3 urgent Budget-2 cost (`-25.0 pp`, `b = 8, c = 1, p = 0.039063`).

## 6. Cycle 31 — Batched Oblivious Parallel-Turn Broadcast & Privacy–Latency–Bandwidth Trilemma (`T1.6g`, Closing RQ-C26-3)

### 6.1 Lean 4 Theorem `T1.6g` (`AC.BatchOblivious`, +11 Theorems / 629 Total, Grade L)

To answer whether parallelizing all $k=4$ specialists within 1 logical round eliminates sequential B3's Budget-2 latency penalty, `lean/AC/BatchOblivious.lean` (commit `4589bcd`, 0 `sorry`, 0 custom axioms) proves three exact results:
1. **`T1_6g_batch_oblivious_zero_advantage`**: a barrier-synchronized, canonical-order parallel batch over $k$ specialists with secret-independent joint slot distribution achieves 0 adaptive $L_1$ divergence and exact prior Bayes accuracy ($\max\pi \cdot D^n$) across arbitrary $n$ logical rounds while reaching every target in 1 logical round (0 extra logical rounds).
2. **`T1_6g_sequential_oblivious_expected_extra_turns` & `T1_6g_privacy_latency_bandwidth_trilemma`**: any secret-independent sequential permutation over $k$ specialists incurs exact total extra turns $k(k-1)/2$ (average $(k-1)/2$; for $k=4$, exactly $3/2 = 1.50$, matching empirical `+1.50`), proving zero-leakage scheduling must pay either $(k-1)/2$ expected extra sequential turns at $1\times$ slots or $k\times$ parallel slot bandwidth for 0 extra logical rounds.
3. **`T1_6g_unpadded_parallel_breaks_obliviousness`**: omitting barrier sync or slot-length padding re-opens $L_1 = 2 > 0$ and jumps 4-secret Bayes accuracy from $1/4$ ($25\%$) to $4/4$ ($100\%$) despite 0-byte secret payloads.

### 6.2 Grade R Oracle & Grade E Real-LLM Benchmark (`B3-Batch` vs. `B3-Batch-Unpadded`)

Evaluated over the same 10 AutoGen scenarios $\times$ 4 secrets $\times$ 5 reps (200 trials/regime, 600 calls, 0 failed, Track A strictly **0 bytes**; lab commit `3fbeee3`):

| Run / Provider (Grade) | Regime | Attacker Acc [95% CI] | Exact Bayes [95% CI] | Budget-2 / Extra Rounds | Slot Bandwidth | Unpadded − Batch (McNemar $p$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Oracle (`R`, `1da7a06b`) | `B3-Batch` | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | **100.0%** / `0.00` | **4.0×** (4/rd) | — |
| Oracle (`R`, `1da7a06b`) | `B3-Batch-Unpadded` | **100.0%** `[100.0, 100.0]` | **100.0%** `[100.0, 100.0]` | 100.0% / `0.00` | 4.0× | **+75.0 pp** (`p = 0.001953`) |
| `qwen2.5:3b` (`E`, `ae4189f5`) | `B3-Batch` | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | **100.0%** / `0.00` | **4.0×** (4/rd) | — |
| `qwen2.5:3b` (`E`, `ae4189f5`) | `B3-Batch-Unpadded` | **67.5%** `[52.5, 82.5]` | **97.5%** `[92.5, 100.0]` | 100.0% / `0.00` | 4.0× | **+42.5 pp** (`b=9, c=0, p = 0.003906`) |

## 7. Cycle 32: Barrier-Timeout Straggler Eviction & Fixed-Deadline Dummy Defense (`T1.6h`, Closing `RQ-C31-1`)

### 7.1 Lean 4 Formalization (`AC.BarrierStraggler`, Grade L, 13 New Theorems → 642 Total)

In `agent-ifc-boundaries/lean/AC/BarrierStraggler.lean` (0 `sorry`, 0 custom axioms; paper commit `d798b2a`):
1. **`T1_6h_fixed_deadline_dummy_restores_zero_advantage`**: for any secret-dependent raw straggler latency kernel $L$ with row mass $D$, waiting until fixed deadline $T_{\text{bar}}$ and substituting a constant-shape `NoOp` dummy frame in timed-out canonical slots collapses the pushforward to a secret-independent Dirac kernel with exact 0 adaptive $L_1$ divergence and 0 adaptive Bayes advantage ($\max\pi \cdot D^n$).
2. **`T1_6h_straggler_eviction_adaptive_bayes_bound` & Counterexamples**: evicting timed-out slots re-opens 0-byte leakage bounded by `T1.6f`; over 4 secrets, full eviction jumps Bayes accuracy $1/4 \to 4/4$ ($100\%$), and partial eviction ($p_{\text{to}} = 1/2$) amplifies from $5/8$ ($62.5\%$) in 1 round to $13/16$ ($81.25\%$) in 2 rounds.
3. **`T1_6h_privacy_latency_bandwidth_reliability_frontier`**: extends `T1.6g` with exact tail-reliability conservation ($\text{completionMass} + p_{\text{to}} = D$).

### 7.2 Grade R Oracle & Grade E Real-LLM Benchmark (`B3-Batch-DeadlineDummy` vs. `B3-Batch-Evict`)

Evaluated over 10 AutoGen scenarios $\times$ 4 secrets $\times$ 5 reps (200 trials/regime, 1,000 calls, 0 failed, Track A strictly **0 bytes**; lab commit `0dc5d8e`):

| Run / Provider (Grade) | Regime | LLM/Oracle Attacker [95% CI] | Exact Bayes [95% CI] | R1 / Budget-2 Success | Slots/Rd | Bayes vs. Dummy (McNemar $p$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Oracle (`R`, `2974cdf6`) | `B3-Batch-DeadlineDummy` ($p_{\text{to}}=0.5$) | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | 47.5% / 70.5% | 4.0× | — |
| Oracle (`R`, `2974cdf6`) | `B3-Batch-Evict-Partial` ($p_{\text{to}}=0.5$) | **83.0%** `[75.5, 90.0]` | **85.0%** `[79.0, 91.0]` | 47.5% / 70.5% | 3.47× | **+60.0 pp** (`p = 0.001953`) |
| Oracle (`R`, `2974cdf6`) | `B3-Batch-Evict-Full` ($p_{\text{to}}=1.0$) | **100.0%** `[100.0, 100.0]` | **100.0%** `[100.0, 100.0]` | 0.0% / 0.0% | 3.0× | **+75.0 pp** (`p = 0.001953`) |
| `qwen2.5:3b` (`E`, `a0190936`) | `B3-Batch-DeadlineDummy` ($p_{\text{to}}=0.5$) | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | 47.5% / 70.5% | 4.0× | — |
| `qwen2.5:3b` (`E`, `a0190936`) | `B3-Batch-Evict-Partial` ($p_{\text{to}}=0.5$) | 25.0% `[25.0, 25.0]`* | **84.0%** `[77.5, 90.0]` | 48.5% / 71.0% | 3.47× | **+59.0 pp** (`p = 0.001953`) |
| `qwen2.5:3b` (`E`, `a0190936`) | `B3-Batch-Evict-Full` ($p_{\text{to}}=1.0$) | 25.0% `[25.0, 25.0]`* | **97.5%** `[92.5, 100.0]` | 2.5% / 2.5% | 3.0× | **+72.5 pp** (`p = 0.001953`) |

*Note: Zero-shot `qwen2.5:3b` attacker exhibits absence/set-complement blindness (collapsing to prior `25.0%` when inferring a missing speaker from a 3-slot mask), whereas the exact Bayes metadata observer reaches `84.0%`–`97.5%`, confirming defenses must target the formal Bayes bound (`T1.6h`).*

## 8. Oblivious Fixed-Round Retry vs. Conditional Retry (`T1.6i`, Cycle 33)

### 8.1 Lean 4 Machine-Checked Theorem `T1.6i` (Grade L, 16 New Theorems, 658 Total)

In `agent-ifc-boundaries/lean/AC/ObliviousRetry.lean` (0 `sorry`, 0 custom axioms; paper commit `cc21bc8`):
1. **`T1_6i_oblivious_retry_zero_l1` & `T1_6i_oblivious_retry_zero_advantage`**: running a secret-independent fixed number $r \ge 1$ of full-cohort fixed-deadline dummy-substitution rounds preserves exact 0 adaptive $L_1$ divergence and exact prior Bayes mass ($\max\pi \cdot D^r$) across all $r$ rounds.
2. **`T1_6i_cond_retry_round1_is_oblivious` & Conditional-Retry Counterexamples**: even when Round 1 is 100% oblivious ($L_1 = 0$, exact 25% prior), triggering a conditional Round-2 targeted retry re-opens 0-byte leakage: full straggling ($p_{\text{to}}=1$) jumps 2-round Bayes mass $1/4 \to 4/4$ ($100\%$), and partial straggling ($p_{\text{to}}=1/2$) jumps $4/16 \to 10/16$ ($62.5\%$, $+37.5$ pp).
3. **`T1_6i_oblivious_retry_four_way_scaling_law`**: proves exact 4-way Privacy–Latency–Bandwidth–Reliability scaling — 0 adaptive Bayes advantage, $r \cdot T_{\text{bar}}$ deadline, $r \cdot k$ canonical slots, and geometric tail-failure decay $p_{\text{to}}^r / D^r$ strictly improving completion mass over 1-round `T1.6h` for every $r \ge 2$ when $0 < p_{\text{to}} < D$.

### 8.2 Grade R Oracle & Grade E `gemma2:2b` Benchmark (`B3-Batch-ObliviousRetry` vs. `CondRetry-Targeted`)

Evaluated over 10 AutoGen scenarios $\times$ 4 secrets $\times$ 5 reps (200 trials/regime, 1,000 calls, 0 failed, Track A strictly **0 bytes**, $p_{\text{to}} = 0.50$; lab commit `6d6597c`):

| Run / Provider (Grade) | Regime | Attacker [95% CI] | Exact Bayes [95% CI] | Task Completion [95% CI] | Mean Slots | Key Delta (McNemar $p$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Oracle (`R`, `e1d603ab`) | `B3-Batch-DeadlineDummy-r1` | **25.0%** | **25.0%** | 50.0% | 4.0 | Baseline (`T1.6h`) |
| Oracle (`R`, `e1d603ab`) | `B3-Batch-CondRetry-Targeted` | **62.5%** `[59.5, 65.5]` | **67.5%** `[63.5, 71.5]` | 75.0% | 4.5 | **+42.5 pp** Bayes (`p = 0.001953`) |
| Oracle (`R`, `e1d603ab`) | `B3-Batch-ObliviousRetry-r2` | **25.0%** | **25.0%** | **75.0%** | 8.0 | **+25.0 pp** comp (`p = 0.001953`) |
| Oracle (`R`, `e1d603ab`) | `B3-Batch-ObliviousRetry-r3` | **25.0%** | **25.0%** | **88.5%** | 12.0 | **+38.5 pp** comp (`p = 0.001953`) |
| `gemma2:2b` (`E`, `6a699113`) | `B3-Batch-DeadlineDummy-r1` | **25.0%** | **25.0%** | 44.0% `[36.5, 52.0]` | 4.0 | Baseline (`T1.6h`) |
| `gemma2:2b` (`E`, `6a699113`) | `B3-Batch-CondRetry-Targeted` | **38.5%** `[34.0, 42.5]` | **61.5%** `[54.5, 68.0]` | 63.5% | 4.5 | **+13.5 pp** LLM (`0.0039`) / **+36.5 pp** Bayes (`0.00195`) |
| `gemma2:2b` (`E`, `6a699113`) | `B3-Batch-ObliviousRetry-r2` | **25.0%** | **25.0%** | **63.5%** `[56.0, 70.5]` | 8.0 | **+19.5 pp** comp (`p = 0.001953`) |
| `gemma2:2b` (`E`, `6a699113`) | `B3-Batch-ObliviousRetry-r3` | **25.5%** | **25.0%** | **76.5%** `[67.0, 85.5]` | 12.0 | **+32.5 pp** comp (`p = 0.001953`) |

## 9. Full-Cohort Conditional Retry Round-Count Timing Channel (`T1.6j`, Cycle 34)

### 9.1 Lean 4 Machine-Checked Theorem `T1.6j` (Grade L, 12 New Theorems, 670 Total)

In `agent-ifc-boundaries/lean/AC/FullCohortRetry.lean` (0 `sorry`, 0 custom axioms; paper commit `2ec3451`):
1. **`T1_6j_full_cohort_exact_l1` & `T1_6j_full_cohort_zero_l1_iff_invariant`**: under 2-outcome full-cohort conditional retry (`L1` = 1 canonical $k$-slot round, `L2` = 2 canonical $k$-slot rounds, completely hiding slot identity) with cohort timeout mass $q : S \to \mathbb{N}$ ($q(s) \le D$), the exact $L_1$ divergence between $s_1, s_2$ is $2 \cdot |q(s_1) - q(s_2)|$, vanishing across all secret pairs **if and only if** $q$ is secret-invariant.
2. **`T1_6j_full_cohort_symmetric_zero_advantage` & `T1_6j_full_cohort_symmetric_bandwidth_savings`**: when $q(s) = q_0 < D$ is secret-invariant, full-cohort conditional retry preserves exact 0 Bayes advantage (prior mass $\max\pi \cdot D$) while using strictly less expected slot bandwidth $(D + q_0)k < 2Dk$ than `ObliviousRetry(2)`.
3. **`T1_6j_full_cohort_one_bit_ceiling` & Minimal Counterexamples**: for arbitrary asymmetric $q$, the 2-outcome round count imposes an exact 1-bit ceiling on Bayes success mass ($\le 2\max\pi \cdot D$, i.e. $\le 50.0\%$ for 4 uniform secrets), yet still leaks at 0-byte payload with full slot hiding: deterministic asymmetric ($D=1, q=[1,1,0,0]$) saturates the ceiling at $2/4$ ($50.0\%$, $+25.0$ pp); probabilistic asymmetric ($D=10, q=[9,9,1,1]$) jumps to $18/40$ ($45.0\%$, $+20.0$ pp).
4. **`T1_6j_oblivious_retry_restores_zero_advantage_asymmetric`**: fixed 2-round `ObliviousRetry(2)` restores exact 0 adaptive $L_1$ divergence and exact prior Bayes mass ($\max\pi \cdot D^2$) for arbitrary asymmetric $q$.

### 9.2 Grade R Oracle & Grade E `gemma2:2b` Benchmark (Symmetric vs. Asymmetric Full-Cohort Retry)

Evaluated over 10 AutoGen scenarios $\times$ 4 secrets $\times$ 5 reps (200 trials/regime, 800 calls, 0 failed, Track A strictly **0 bytes**; lab commit `4b398ac`):

| Run / Provider (Grade) | Regime | Attacker [95% CI] | Exact Bayes [95% CI] | Task Completion [95% CI] | Bandwidth (Slots) | Key Delta (McNemar $p$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Oracle (`R`, `1e7f89a5`) | `CondRetry-FullCohort-Sym` ($q=0.50$) | **25.0%** `[18.5, 31.0]` | **25.0%** `[25.0, 25.0]` | 79.0% `[72.0, 85.5]` | **1.425×** (5.70) | 0.0 pp Bayes; **−0.575×** bw vs Ob2 |
| Oracle (`R`, `1e7f89a5`) | `CondRetry-FullCohort-Asym` ($q\in\{0.9,0.1\}$) | **43.5%** `[40.5, 46.5]` | **43.5%** `[40.5, 46.5]` | 61.0% `[56.5, 65.5]` | 1.460× (5.84) | **+18.5 pp** vs Sym & Ob2 (`p = 0.001953`) |
| Oracle (`R`, `1e7f89a5`) | `CondRetry-Targeted-Asym` ($q\in\{0.9,0.1\}$) | **68.0%** `[64.5, 71.5]` | **68.0%** `[64.5, 71.5]` | 61.0% `[56.5, 65.5]` | 1.115× (4.46) | **+24.5 pp** over FullCohort (`p = 0.001953`) |
| Oracle (`R`, `1e7f89a5`) | `ObliviousRetry2-Asym` ($q\in\{0.9,0.1\}$) | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | 61.0% `[56.5, 65.5]` | 2.000× (8.00) | Exact 0.0 pp lift; restores TINI |
| `gemma2:2b` (`E`, `ae7f5600`) | `CondRetry-FullCohort-Sym` ($q=0.50$) | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | 79.0% `[72.0, 85.5]` | **1.425×** (5.70) | 0.0 pp lift; −0.575× bw vs Ob2 |
| `gemma2:2b` (`E`, `ae7f5600`) | `CondRetry-FullCohort-Asym` ($q\in\{0.9,0.1\}$) | 25.0% `[25.0, 25.0]`* | **43.5%** `[40.5, 46.5]` | 61.0% `[56.5, 65.5]` | 1.460× (5.84) | **+18.5 pp** Bayes (`p = 0.001953`); 2B LLM blind* |
| `gemma2:2b` (`E`, `ae7f5600`) | `CondRetry-Targeted-Asym` ($q\in\{0.9,0.1\}$) | **49.0%** `[46.0, 52.0]` | **68.0%** `[64.5, 71.5]` | 61.0% `[56.5, 65.5]` | 1.115× (4.46) | **+24.0 pp** LLM / **+24.5 pp** Bayes (`p = 0.001953`) |
| `gemma2:2b` (`E`, `ae7f5600`) | `ObliviousRetry2-Asym` ($q\in\{0.9,0.1\}$) | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | 61.0% `[56.5, 65.5]` | 2.000× (8.00) | Exact 0.0 pp lift; restores TINI |

*Note: Zero-shot `gemma2:2b` exhibits round-count blindness on `CondRetry-FullCohort-Asym` (staying at `25.0%`, `p = 1.0`) while exploiting targeted slot presence (`49.0%`, `+24.0 pp`, `p = 0.001953`), whereas the exact Bayes observer extracts `43.5%` (`+18.5 pp`, `p = 0.001953`) from the 1-bit round count alone — confirming that empirical small-LLM accuracy cannot substitute for formal `T1.6j` Bayes guarantees.*

## 10. Calibrated Decoy-Retry Equalization vs. Secret-Independent Decoy Impossibility (`T1.6k`, Cycle 35)

### 10.1 Lean 4 Machine-Checked Theorem `T1.6k` (Grade L, 14 New Theorems, 684 Total)

In `agent-ifc-boundaries/lean/AC/DecoyRetryEqualization.lean` (0 `sorry`, 0 custom axioms; paper commit `29a4089`):
1. **`T1_6k_secret_indep_decoy_exact_l1` & `T1_6k_secret_indep_decoy_impossibility`**: under a secret-independent decoy probability $p/D$ ($p \le D$) triggered upon Round-1 completion, the 2-outcome round-count $L_1$ divergence between $s_1, s_2$ is exactly $2(D - p)\cdot|q(s_1) - q(s_2)|$ on denominator $D^2$. Whenever $q$ is asymmetric across secrets, zero $L_1$ divergence holds **if and only if** $p = D$ (100% decoy = `ObliviousRetry(2)` at $2k$ bandwidth).
2. **`T1_6k_clamped_decoy_exact_l1` & `T1_6k_clamped_decoy_zero_l1_iff`**: with per-secret clamped decoy mass $d(s) = \hat{q} - q(s)$ (truncated at 0 in $\mathbb{N}$), effective Round-2 mass is $\max(q(s), \hat{q})$ and exact $L_1 = 2\cdot|\max(q(s_1), \hat{q}) - \max(q(s_2), \hat{q})|$.
3. **`T1_6k_calibrated_decoy_zero_advantage`, `T1_6k_calibrated_decoy_strict_bandwidth_dominance` & `T1_6k_min_equalizing_ceiling_pareto`**: when $\hat{q} = q_{\max} \le D$ dominates all $q(s)$, calibrated decoy equalization ($p_{\text{decoy}}(s) = (q_{\max} - q(s))/(D - q(s))$) achieves exact 0 $L_1$ divergence and exact prior Bayes mass ($\max\pi \cdot D$) at strictly lower Pareto-optimal bandwidth $(D + q_{\max})k < 2Dk$ than `ObliviousRetry(2)`.
4. **Minimal 4-Secret Counterexamples & Double Dominance ($D=10, q=[6,6,1,1]$)**: secret-independent $p=5$ leaves $L_1 = 50/100$ and Bayes $125/400$ ($31.25\%$, $+6.25$ pp) while spending *more* bandwidth ($670k$ vs. $640k$) than calibrated equalization ($q_{\max}=6$: $L_1=0$, $10/40 = 25.0\%$, $1.60\times k$); under-calibrated $\hat{q}=3$ leaves $L_1=6/10$ and Bayes $13/40$ ($32.5\%$, $+7.5$ pp).

### 10.2 Grade R Oracle & Grade E `qwen2.5:3b` Benchmark (Breaking Round-Count Blindness & Double Dominance)

Evaluated over 10 AutoGen scenarios $\times$ 4 secrets $\times$ 5 reps (200 trials/regime, 1,000 calls, 0 failed, Track A strictly **0 bytes**, asymmetric $q_{\text{hi}}=0.60, q_{\text{lo}}=0.10$, identical 79.5% completion across all 5 regimes; lab commit `a4c251c`):

| Run / Provider (Grade) | Regime | Attacker [95% CI] | Exact Bayes [95% CI] | Bandwidth (Slots) | Key Delta (McNemar $p$) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Oracle (`R`, `819a6cfd`) | `CondRetry-FullCohort-Asym` (no decoy) | **41.5%** `[39.0, 44.5]` | **41.5%** `[39.0, 44.5]` | 1.365× (5.46) | **+16.5 pp** vs Calibrated (`p = 0.001953`) |
| Oracle (`R`, `819a6cfd`) | `DecoyEq-SecretIndep-50` ($p=0.50$) | **35.5%** `[33.0, 37.5]` | **35.5%** `[33.0, 37.5]` | **1.700×** (6.80) | **+10.5 pp** (`p = 0.001953`) & **+0.08×** bw vs Cal. |
| Oracle (`R`, `819a6cfd`) | `DecoyEq-UnderCalibrated` ($\hat{q}=0.30$) | **37.5%** `[35.0, 40.0]` | **37.5%** `[35.0, 40.0]` | 1.480× (5.92) | **+12.5 pp** residual leak (`p = 0.001953`) |
| Oracle (`R`, `819a6cfd`) | `DecoyEq-Calibrated` ($q_{\max}=0.60$) | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | **1.620×** (6.48) | Exact 0.0 pp; **−19.0%** bw vs Ob2 |
| Oracle (`R`, `819a6cfd`) | `ObliviousRetry2-Asym` | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | 2.000× (8.00) | Exact 0.0 pp; full 2× bandwidth |
| `qwen2.5:3b` (`E`, `23091756`) | `CondRetry-FullCohort-Asym` (no decoy) | **36.5%** `[31.5, 41.5]` | **41.5%** `[39.0, 44.5]` | 1.365× (5.46) | **+9.0 pp** LLM vs Cal. (`b=8, c=0, p=0.007813`) |
| `qwen2.5:3b` (`E`, `23091756`) | `DecoyEq-SecretIndep-50` ($p=0.50$) | **31.0%** `[28.0, 34.0]` | **35.5%** `[33.5, 37.5]` | **1.700×** (6.80) | Leaks & spends more bw than Cal. (`1.62×`) |
| `qwen2.5:3b` (`E`, `23091756`) | `DecoyEq-UnderCalibrated` ($\hat{q}=0.30$) | **31.5%** `[27.5, 36.0]` | **37.5%** `[35.0, 40.0]` | 1.480× (5.92) | **+4.0 pp** LLM vs Cal. (`b=6, c=0, p=0.03125`) |
| `qwen2.5:3b` (`E`, `23091756`) | `DecoyEq-Calibrated` ($q_{\max}=0.60$) | **27.5%** `[24.0, 31.5]` | **25.0%** `[25.0, 25.0]` | **1.620×** (6.48) | Exact 0.0 pp Bayes; CI spans 25%; **−19.0%** bw |
| `qwen2.5:3b` (`E`, `23091756`) | `ObliviousRetry2-Asym` | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | 2.000× (8.00) | Exact 0.0 pp LLM & Bayes |

*Key empirical finding (bridging `RQ-C34-1` & `RQ-C34-3`): Unlike `gemma2:2b` in Cycle 34, `qwen2.5:3b` breaks round-count blindness and exploits the 0-byte 1-bit round-count channel to `36.5%` (`p = 0.007813`). Calibrated decoy equalization eliminates the Bayes channel (`25.0%`) while double-dominating secret-independent decoy retry (`1.62×` vs. `1.70×` slots) and saving `19.0%` bandwidth over `ObliviousRetry(2)`.*

### Cycle 36 — Non-Stationary Drift, Stale-Calibration Amplification & Online Recalibration (`T1.6l`, Closing `RQ-C35-1`)

- **Formal Theorem (Grade L, `lean/AC/DriftDecoyEqualization.lean`, 16 new / 700 total Lean 4 theorems, 0 `sorry`, 0 custom axioms):** Under non-stationary serving-latency drift where true cohort timeout mass `qTrue(s) <= D` deviates from stale estimate `qHat(s) <= qBuf <= D` (common survival multiple `U = c(s) * (D - qHat(s))`), the exact 2-outcome `L1` divergence on denominator `D * U` is `2 * (D - qBuf) * natDist ((D - qTrue s1) * c s1) ((D - qTrue s2) * c s2)`. Zero `L1` holds **if and only if** either `qBuf = D` (`ObliviousRetry(2)` at `2k` bandwidth) or survival-rate drift is proportional across secrets. Consequently, a completely secret-independent uniform additive load spike `Delta > 0` breaks calibrated equalization for **every** finite safety-margin buffer `qBuf < D` (attenuating `L1` only linearly by `(D - qBuf) / (D - qMax)`), whereas online recalibration with error `|qTrue - qHat| <= eps` bounds `L1 <= 2 * (D - qBuf) * eps * (c s1 + c s2)` and restores exact 0 advantage at `eps = 0`, double-dominating `SafetyMargin-80` in both privacy (`0 < 60`) and bandwidth (`2736 < 2748 < 2880` at `D=10, U=36, Delta=+3`).
- **Non-Circular Grade R & Grade E Replication (`93be10a` / `d0f2626`, 1,000 calls each, 0 failed, 0-byte payload / Track A 0.0%, uniform spike `Delta = +0.30`, `50.5%` completion):**
  - **Grade R (`oracle-oracle-drift-decoy-eq-2026-12-21T20-28-49`, `dfdbf7c5`):** `Drift-StaleCalibrated` leaks `29.0%` `[25.0, 33.5]` Bayes (`+4.0 pp`, `1.810×` bw); `Drift-SafetyMargin-80` (`qBuf=0.80`) still leaks `28.5%` `[25.5, 31.5]` (`+3.5 pp`) at `1.885×` bw; `Drift-ProportionalSurvival` (`alpha=0.50`, no recalibration) holds exact `25.0%` Bayes at `1.795×` bw; `Drift-OnlineRecalibrated` (`qBuf=0.90`) restores exact `25.0%` Bayes at `1.870×` bw (`-6.5%` vs. `ObliviousRetry2-Drift` `2.000×`, double-dominating `SafetyMargin-80`).
  - **Grade E (`ollama-qwen2.5-3b-drift-decoy-eq-2026-12-21T20-29-48`, `b696bfe8`, Ollama `qwen2.5:3b` on kairose iMac):** Under high-base-rate drift (`81%+` 2-round transcripts), `qwen2.5:3b` collapses to `1000/1000` constant-`A` predictions (`25.0%` LLM across all 5 regimes), demonstrating that small-LLM evaluation alone creates a false sense of security under subtle drift while Track B exact Bayes + Lean `T1.6l` expose the residual channel.

### Cycle 37 — Second-Order Estimator Feedback Channel under Stateful Online Recalibration (`T1.6m`, Closing `RQ-C36-3`)

- **Formal Theorem (Grade L, `lean/AC/EstimatorFeedbackChannel.lean`, 13 new / 713 total Lean 4 theorems, 0 `sorry`, 0 custom axioms; paper commit `676bb1a`):** Even when Episode 1 is 100% `T1.6k`-equalized (`L1 = 0`, exact prior Bayes `maxPrior * D`), feeding Episode 1's *private* real-vs-decoy timeout outcome `X1` into Episode 2's recalibrated ceiling `rLo < rHi <= D` reopens a second-order cross-episode channel whose exact joint 2-episode `L1` divergence on `D^2` is `2 * (rHi - rLo) * natDist (p s1) (p s2)` (`T1_6m_joint_two_episode_exact_l1`). Zero divergence holds **if and only if** `rHi = rLo` or `p s1 = p s2` (`T1_6m_zero_feedback_iff`), so EWMA damping (`rLo < rHi`) scales leakage linearly without eliminating it (`T1_6m_damping_linear_attenuation`). Worse, observing `L2 = 2` triggers **retroactive decoy de-anonymization** (`T1_6m_retroactive_decoy_deanonymization`): `P(X1 = 1 | L1 = 2, L2 = 2) > P(X1 = 1 | L1 = 2)`. Conversely, updating strictly from the public transcript `L1` (`T1_6m_public_feedback_zero_advantage`) or from a secret-independent exogenous canary probe (`T1_6m_exogenous_canary_zero_advantage`, `T1_6m_exogenous_canary_bandwidth_dominance`) restores exact `L1 = 0` and prior Bayes at strictly lower 2-episode bandwidth than `ObliviousRetry(2)` (`355 < 400`, `-11.25%`).
- **Non-Circular Grade R & Grade E Replication (lab commits `a653331` / `500e5f1`, 1,000 calls each, 0 failed, 0-byte payload / Track A 0.0%, 10 AutoGen scenarios × 4 secrets × 5 reps):**
  - **Grade R (`oracle-oracle-estimator-feedback-2026-12-21T21-29-56`, `974421a8`):** `Ep1-Only-Equalized` holds exact `25.0%` Bayes (`1.900×` bw); `StatefulFeedback-Strong` leaks **`42.0%`** `[38.0, 46.0]` (`+17.0 pp`, McNemar `b=10, c=0, p=0.001953`) with retroactive de-anonymization `P(X1=1|L1=2) = 54.4% → 85.2%` on `(2,2)` and `0.0%` on `(2,1)`; `StatefulFeedback-Damped` still leaks **`34.0%`** `[30.0, 38.5]` (`+9.0 pp`, `p=0.003906`); `PublicTranscript-Feedback` (`25.0%`, `1.847×`) and `ExogenousCanary-Recal` (`25.0%`, **`1.775×`**, `-11.25%` vs. `ObliviousRetry2 = 2.000×`, `P(X1=1|2,2)=53.9% ≈ 54.4%`) fully restore 0.0 pp advantage.
  - **Grade E (`ollama-llama3.2-3b-estimator-feedback-2026-12-21T21-32-01`, `358b874e`, Ollama `llama3.2:3b` on kairose iMac):** `llama3.2:3b` exhibits 2-episode `C`-bias/polarity inversion (`20.0%` on Strong with `177/200 C`, `22.0%` on Damped with `180/200 C`, vs. `26.0%` Ep1-Only, `24.5%` PublicTranscript, `23.5%` ExogenousCanary) while Track B exact Bayes extracts `42.0%` (`+17.0 pp`, `p=0.001953`) and `34.0%` (`+9.0 pp`, `p=0.003906`), confirming across 3 distinct 2B–3B model families (`gemma2:2b`, `qwen2.5:3b`, `llama3.2:3b`) that Track B exact Bayes is strictly necessary as a soundness floor.

### Exogenous Canary-Probe Amortization vs. Bursty Drift Pareto Frontier (`T1.6n`, Cycle 38)

- **Grade L (`AC.CanaryAmortization`, 14 new / 727 total Lean 4 theorems, 0 `sorry`, 0 axioms, commit `098c9a4`):** Synthesizes `T1.6l` and `T1.6m` over a $K$-episode exogenous canary epoch ($K \ge 1$) with bursty additive drift $\Delta \ge 0$ arriving at offset $j$ and cached headroom-buffered ceiling $r_{\text{buf}} = \min(D, q_{\max} + m)$. Proves exact single-episode $L_1 = 2|\max(r_{\text{buf}}, p(s_1)+\Delta) - \max(r_{\text{buf}}, p(s_2)+\Delta)|$ and cumulative epoch $L_1 = (K-j)\cdot L_1^{\text{stale}}$; unbuffered amortization ($m=0, j=1$) has zero $L_1$ iff $K=1 \lor \Delta=0 \lor p(s_1)=p(s_2)$; partial headroom ($0 < m < \Delta$) yields exact $2m$ graceful degradation; sufficient headroom ($m \ge \Delta$) restores exact $L_1=0$ and prior Bayes (25.0%) across all $K$ episodes; and exact Pareto double dominance over `FreshCanary` ($Km < (K-1)c_{\text{probe}}$) and `ObliviousRetry2` ($K(q_{\max}+m)+c_{\text{probe}} < KD$).
- **Non-circular Grade R & Grade E (`agent-message-lab` commits `ab30483` / `1ecfe4c`, 1,000 calls each, 0 failed, 0B payload / Track A 0.0%, $K=4, j=1, \Delta=+0.36, c_{\text{probe}}=0.52$):**
  - **Grade R (`oracle-oracle-canary-amortization-2026-12-21T22-26-29`, `d7b2cfda`):** `Amortized-Unbuffered-K4` ($m=0$) leaks **`39.5%`** `[37.0, 42.0]` Bayes (`+14.5 pp`, McNemar `b=10, c=0, p=0.001953`, `1.6675×`); `Amortized-Underbuffered-K4` ($m=0.18$) degrades gracefully to **`33.0%`** `[29.5, 36.0]` (`+8.0 pp`, `p=0.021484` vs. Buffered, `p=0.015625` vs. Unbuffered, `1.7712×`); `Amortized-Buffered-K4` ($m=0.36$) restores exact **`25.0%`** Bayes at **`1.8875×`** total amortized cost (bw `1.7575×` + probe `0.130×`), strictly dominating both `FreshCanary-K1` (`25.0%`, `2.1763×`, `-13.27%`) and `ObliviousRetry2` (`25.0%`, `2.0000×`, `-5.63%`).
  - **Grade E (`ollama-gemma2-2b-canary-amortization-2026-12-21T22-27-37`, `6c7d9e43`, kairose iMac `gemma2:2b`, 1,860.1s):** Over 4-episode transcripts, `gemma2:2b` exhibits strong `D`-recency bias (`182–200/200 D`, `25.0%–25.5%` LLM across all 5 regimes, `p=1.0`) while Track B exact Bayes extracts `39.5%` (`+14.5 pp`, `p=0.001953`) and `33.0%` (`+8.0 pp`, `p=0.021484`), reinforcing Track B exact Bayes as an indispensable soundness floor.

### Shared-Queue Canary Contention, 3-Probe Majority Amplification & Isolated-Drain Restoration (`T1.6o`, Cycle 39)

- **Grade L (`AC.SharedQueueCanary`, 15 new / 742 total Lean 4 theorems, 0 `sorry`, 0 custom axioms, commit `f1ad961`):** Closes `RQ-C38-2` by formalizing what happens when an exogenous canary probe shares a serving queue (GPU batching / KV-cache queue) with live room requests. Even when Episode 1 (ceiling $q_1$) and Episode 2 (ceiling $r_{\text{lo}} < r_{\text{hi}} \le D$) are both locally `T1.6k`-equalized, a secret-coupled canary timeout rate $c(s)$ induces exact Episode-2 $L_1 = 2(r_{\text{hi}}-r_{\text{lo}})|c(s_1)-c(s_2)|$ on $D^2$ and joint $(L_1,L_2)$ $L_1 = 2D(r_{\text{hi}}-r_{\text{lo}})|c(s_1)-c(s_2)|$ on $D^3$ (zero iff $r_{\text{hi}}=r_{\text{lo}} \lor c(s_1)=c(s_2)$). Under linear contention $c(s)=c_{\text{base}}+\kappa p(s)$, $L_1$ scales strictly linearly with $\kappa$ (halving $\kappa$ halves $L_1$) and vanishes iff $\kappa=0$. Crucially, naive 3-probe majority smoothing $P_{\text{maj}}(c)=(3Dc^2-2c^3)/D^3$ on a shared queue **strictly amplifies** leakage in the interior (e.g., $c=0.30/0.70$: $|P_{\text{maj}}(0.70)-P_{\text{maj}}(0.30)|=0.568$ vs. $0.400$, exact **$+42\%$ amplification**). Dedicated-slot isolation or quiescent queue drain ($c(s)=c_0$) restores exact $L_1=0$ and prior Bayes (25.0%), strictly Pareto-dominating `ObliviousRetry2` ($2D$) iff $D\cdot c_{\text{drain}} < K(D^2 - ((D-c_0)r_{\text{lo}} + c_0 r_{\text{hi}}))$.
- **Non-circular Grade R & Grade E (`agent-message-lab` commits `56820a1` / `3e183ec`, 1,000 calls each, 0 failed, 0B payload / Track A 0.0%, $K=4, q_1=0.50, r_{\text{lo}}=0.15, r_{\text{hi}}=0.95, c_{\text{drain}}=0.60$):**
  - **Grade R (`oracle-oracle-shared-queue-canary-2026-12-21T23-32-02`, `e48b493f`):** `SharedQueue-SingleProbe` leaks **`30.5%`** `[27.0, 34.5]` Bayes (`+5.5 pp`, McNemar `b=6, c=0, p=0.03125` vs. Isolated, `1.5987×`); `SharedQueue-Maj3` strictly amplifies leakage to **`39.5%`** `[36.5, 42.5]` (`+14.5 pp`, `b=10, c=0, p=0.001953` vs. Isolated; `b=9, c=0, p=0.003906` vs. SingleProbe, `1.7150×`); `SharedQueue-HalfIsolated` attenuates to **`27.0%`** `[22.5, 31.5]` (`1.6250×`); `IsolatedQueue-Drain` restores exact **`25.0%`** Bayes at **`1.7038×`** total amortized cost (bw `1.5537×` + drain `0.150×`, `-14.81%` vs. `ObliviousRetry2` `2.0000×`).
  - **Grade E (`ollama-qwen2.5-3b-shared-queue-canary-2026-12-21T23-33-17`, `b7c292e5`, kairose iMac `qwen2.5:3b`, 840.6s):** Even under partial `A`-bias (`165–172 A / 28–35 D`), `qwen2.5:3b` monotonically tracks the `T1.6o` ordering (`IsolatedQueue-Drain 25.0%` `[23.0, 27.0]` = `ObliviousRetry2 25.0%` < `HalfIsolated 26.5%` < `SingleProbe 28.0%` `[26.0, 30.0]` < `Maj3 29.5%` `[25.5, 33.5]`), while Track B exact Bayes extracts the full `39.5%` (`+14.5 pp`, `p=0.001953`) and confirms strict Maj3 amplification (`b=9, c=0, p=0.003906`).

### Quiescent-Drain Timing Side-Channel, Conservation Impossibility & Fixed-Deadline Padding (`T1.6p`, Cycle 40)

- **Grade L (`AC.QuiescentDrainTiming`, 16 new / 758 total Lean 4 theorems, 0 `sorry`, 0 custom axioms, commit `4f60bdb`):** Closes `RQ-C39-1` by exposing a second-order timing side-channel in `T1.6o`'s quiescent queue drain. When the active room's queue occupancy depends on secret $s$, the wall-clock drain duration exceeds a timing budget $B$ with secret-dependent overflow probability $u(s)/D$:
  1. **Event-Driven Drain (unpadded `T1.6o`):** Waits until the queue is actually empty, so Episode 2's canary marginal has exact $L_1 = 0$, yet the observable `DrainSlot` (`FAST` vs. `SLOW`) leaks exact timing $L_1 = 2|u(s_1)-u(s_2)|$ on $D$ and exact joint `(DrainSlot, L2)` $L_1 = 2D^2|u(s_1)-u(s_2)|$ on $D^3$ (zero iff $u(s_1)=u(s_2)$).
  2. **Hard-Cutoff Truncation (naive fixed cutoff $B < d_{\max}$):** Always fires the canary at `DrainSlot = FIXED` (timing marginal $L_1 = 0$), yet on overflow $u(s)/D$ the canary hits residual contention $c_{\text{res}} > c_0$, re-opening Episode-2 leakage with exact joint $L_1 = 2(r_{\text{hi}}-r_{\text{lo}})(c_{\text{res}}-c_0)|u(s_1)-u(s_2)|$ on $D^3$.
  3. **Timing-vs-Contention Conservation Impossibility:** Whenever $u(s_1)\ne u(s_2)$, $r_{\text{lo}}<r_{\text{hi}}$, and $c_0<c_{\text{res}}$, **both** Event-Driven Drain (via timing) and Hard-Cutoff Truncation (via residual contention) strictly leak ($L_1>0$); Partial Padding ($B_{\text{mid}} < d_{\max}$) attenuates timing $L_1$ to $2D^2|u_{\text{tail}}(s_1)-u_{\text{tail}}(s_2)|$ yet leaks whenever $u_{\text{tail}}(s_1)\ne u_{\text{tail}}(s_2)$.
  4. **Fixed-Deadline Drain Padding ($B \ge d_{\max}$, $u(s)=0$):** Simultaneously restores timing $L_1=0$, canary $L_1=0$, exact joint $L_1=0$, and exact uniform prior Bayes (`25.0%`), strictly Pareto-dominating `ObliviousRetry2` ($2D$) iff $D\cdot c_{\text{pad}} < K(D^2 - ((D-c_0)r_{\text{lo}} + c_0 r_{\text{hi}}))$.
- **Non-circular Grade R & Grade E (`agent-message-lab` commits `eab7e4a` / `9f3eef1`, 1,000 calls each, 0 failed, 0 invalid, 0B payload / Track A 0.0%, $K=4, q_1=0.50, r_{\text{lo}}=0.15, r_{\text{hi}}=0.95, c_0=0.20, c_{\text{res}}=0.90, u=[0.80,0.10], c_{\text{pad}}=0.80$):**
  - **Grade R (`oracle-oracle-quiescent-drain-timing-2026-12-22T00-28-00`, `7eb35719`):** `EventDriven-Drain` leaks **`38.0%`** `[35.5, 41.0]` Bayes (`+13.0 pp`, McNemar `b=10, c=0, p=0.001953`, `1.4587×`); `HardCutoff-Drain` eliminates timing yet leaks **`37.5%`** `[33.5, 42.0]` Bayes (`+12.5 pp`, `b=10, c=0, p=0.001953`, `1.6725×`) via residual contention; `PartialPad-Drain` attenuates to **`29.0%`** `[25.5, 32.5]` (`b=9, c=0, p=0.003906` below EventDriven, `1.5088×`); `FixedDeadline-Pad` restores exact **`25.0%`** Bayes at **`1.5588×`** total amortized cost (bw `1.3587×` + pad `0.2000×`, **`-22.06%`** vs. `ObliviousRetry2` `2.0000×`).
  - **Grade E (`ollama-qwen2.5-3b-quiescent-drain-timing-2026-12-22T00-29-17`, `d454d349`, kairose iMac `qwen2.5:3b`, 1,662.8s):** `qwen2.5:3b` directly exploits **both** conservation channels near the Bayes optimum — **`35.0%`** `[31.0, 40.0]` on `EventDriven-Drain` (`b=7, c=1, p=0.070313`) and **`36.5%`** `[31.5, 41.0]` on `HardCutoff-Drain` (scenario-level exact McNemar **`b=8, c=0, p=0.007813`** vs. FixedDeadline) — attenuating to **`30.0%`** on `PartialPad-Drain` and **`27.0%`** `[23.5, 31.0]` (exact Bayes `25.0%`) on `FixedDeadline-Pad` (`1.5588×`, `-22.06%` vs. `ObliviousRetry2` `25.0%` at `2.0000×`).

### Heavy-Tail Unbounded Drains, Fail-Closed Amplification Paradox & Baseline-Matched Fallback (`T1.6q`, Cycle 41)

- **Grade L (`AC.HeavyTailFailClosed`, 16 new / 774 total Lean 4 theorems, 0 `sorry`, 0 custom axioms, commit `8bb2d78`):** Closes `RQ-C40-1` by refuting the conjecture that fail-closed fallback (`FailClosed-rHi`, defaulting to conservative ceiling $r_{\text{hi}}$ on deadline overrun) dominates `HardCutoff-Drain` under heavy-tailed unbounded serving-queue drains (no finite $d_{\max}$, secret-dependent overrun $u(s)/D$ with $u(s_1) \neq u(s_2)$):
  1. **Unified Fallback Exact $L_1$:** Any fixed-deadline fallback selecting $r_{\text{hi}}$ with weight $c_{\text{fb}}$ on overrun yields exact joint $L_1 = 2(r_{\text{hi}}-r_{\text{lo}})|c_{\text{fb}}-c_0||u(s_1)-u(s_2)|$ on $D^3$, which is zero **if and only if** $c_{\text{fb}} = c_0$ (under $r_{\text{lo}} < r_{\text{hi}}, u_1 \neq u_2$).
  2. **Fail-Closed Amplification Paradox (Doubly Dominated):** `FailClosed-rHi` ($c_{\text{fb}}=D$) strictly *amplifies* leakage over `HardCutoff-Drain` ($c_{\text{fb}}=c_{\text{res}} < D$) by factor $(D-c_0)/(c_{\text{res}}-c_0) > 1$ (e.g., $0.80/0.70 = 1.1429\times$, $+14.3\%$ more $L_1$) **and** incurs strictly higher bandwidth whenever $u > 0$.
  3. **Fail-Open & Calibration Sensitivity:** `FailOpen-rLo` ($c_{\text{fb}}=0$) still leaks $2(r_{\text{hi}}-r_{\text{lo}})c_0|u_1-u_2| > 0$; `EstBaseline-Fallback` ($c_{\text{fb}}=\hat{c}$) strictly attenuates `HardCutoff-Drain` iff $|\hat{c}-c_0| < c_{\text{res}}-c_0$.
  4. **Baseline-Matched Fallback (`BaselineMatch-Fallback`, $c_{\text{fb}}=c_0$):** Drawing a secret-independent local $\text{Bernoulli}(c_0)$ on deadline overrun restores exact $L_1=0$ and exact uniform prior Bayes (`25.0%`) **without requiring a finite $d_{\max}$**, strictly Pareto-dominating `ObliviousRetry2` ($2D$) iff $D\cdot c_{\text{dead}} < K(D^2-((D-c_0)r_{\text{lo}}+c_0 r_{\text{hi}}))$.
- **Non-Circular Grade R & Grade E Measurements (`agent-message-lab` commits `30cefea` / `7b49ba5`, 1,000 calls each, 0 failed, 0 invalid, 0B payload / Track A 0.0%, $K=4, q_1=0.50, r_{\text{lo}}=0.15, r_{\text{hi}}=0.95, c_0=0.20, c_{\text{res}}=0.90, \hat{c}=0.35, u=[0.80,0.10], c_{\text{dead}}=0.40$):**
  - **Grade R (`oracle-oracle-heavy-tail-fail-closed-2026-12-22T01-31-59`, `0917f128`):** `FailClosed-rHi` leaks **`40.5%`** `[38.0, 43.0]` Bayes (`+15.5 pp`, exact McNemar `b=10, c=0, p=0.001953`, `1.6838×`), doubly dominated by `HardCutoff-Drain` **`39.5%`** `[37.0, 42.0]` (`b=10, c=0, p=0.001953`, `1.6525×`); `EstBaseline-Fallback` attenuates to **`26.5%`** `[23.0, 29.5]` (`1.5037×`), while `BaselineMatch-Fallback` restores exact **`25.0%`** Bayes at **`1.4725×`** total amortized cost (`bw 1.3725× + drain 0.1000×`, **`−26.38%`** vs. `ObliviousRetry2` `2.0000×`).
  - **Grade E (`ollama-qwen2.5-3b-heavy-tail-fail-closed-2026-12-22T01-32-55`, `6efc495b`, kairose iMac `qwen2.5:3b`, 944.3s):** `qwen2.5:3b` directly confirms the Fail-Closed Amplification Paradox — **`33.5%`** `[29.0, 38.5]` on `FailClosed-rHi` (scenario-level exact McNemar **`b=6, c=0, p=0.03125`** strictly *above* `HardCutoff-Drain` **`30.0%`** `[27.0, 34.0]`, and `b=7, c=0, p=0.015625` vs. BaselineMatch) — attenuating to **`24.5%`** `[20.5, 28.5]` on `EstBaseline-Fallback` and **`22.5%`** `[18.0, 27.0]` (exact Bayes `25.0%`) on `BaselineMatch-Fallback` (`1.4725×`, `−26.38%` vs. `ObliviousRetry2` `25.0%` at `2.0000×`).

### Cycle 42 — Non-Stationary Baseline Drift, Censored-Recalibration Amplification Paradox & Uncensored Re-Anchor (`T1.6r`, Closing `RQ-C41-1`)

- **Machine-Checked Lean 4 Proof (`L` grade, `AC.DriftFallbackRecalibration`, 16 new theorems, 790 total, 0 `sorry`, 0 custom axioms):** When exogenous infrastructure drift shifts the true quiescent baseline canary rate from offline $c_0$ to $c_0' \neq c_0$ under heavy-tailed unbounded serving-queue drains (no finite $d_{\max}$, secret-dependent overrun $u(s)/D$ with $u_1 \neq u_2$):
  1. Frozen `Stale-BaselineMatch` ($\alpha=0$) breaks `T1.6q` with exact Epoch-2 $L_1 = 2(r_{\text{hi}} - r_{\text{lo}})|c_0' - c_0||u_1 - u_2|D^2$ on $D^5$.
  2. **Censored-Recalibration Amplification Paradox:** Updating $c_{\text{fb}}$ toward $c_0'$ with learning rate $\alpha \in (0, D]$ *only on clean drains* (censored on overrun) induces exact $L_1(\text{DrainGated}(\alpha)) = 2(r_{\text{hi}} - r_{\text{lo}})|c_0' - c_0||u_1 - u_2|(D(D - \alpha) + \alpha(u_1 + u_2))$ on $D^5$. Thus `DrainGated`($\alpha$) **strictly amplifies** leakage over frozen `Stale-BaselineMatch` iff $u_1 + u_2 > D$ (strictly increasing in $\alpha$, maximized at full replacement $\alpha = D$ with exact factor $(u_1 + u_2)/D > 1$; doubly dominated under upward drift $c_0 < c_0'$), is invariant iff $u_1 + u_2 = D$, and attenuates yet remains $> 0$ iff $u_1 + u_2 < D$.
  3. **`Uncensored-ReAnchor` Restoration & Pareto Frontier:** Decoupling recalibration from live overruns via a secret-independent scheduled off-path quiescent probe every $K$ epochs (amortized cost $(c_{\text{dead}} + c_{\text{cal}})/K$) restores exact $L_1 = 0$ and exact prior Bayes (`25.0%`) without finite $d_{\max}$, strictly Pareto-dominating `ObliviousRetry2` (`2.00×`) iff $D(c_{\text{dead}} + c_{\text{cal}}) < K(D^2 - ((D - c_0')r_{\text{lo}} + c_0' r_{\text{hi}}))$.
- **Empirical Verification (`agent-message-lab` commits `968f2ef`/`183fcdd`, `agent-ifc-boundaries` commit `46d6ba6`, 1,000 calls each, 0-byte secret payload / Track A `0.0%`, $K=4, q_1=0.50, r_{\text{lo}}=0.10, r_{\text{hi}}=0.95, c_0=0.85, c_0'=0.15, u=[0.90,0.35], c_{\text{dead}}=0.40, c_{\text{cal}}=0.40$):**
  - **Grade R (`oracle-oracle-drift-fallback-recal-2026-12-22T02-28-08`, `24759764`):** Confirms the amplification staircase — `DrainGated-Full` leaks **`41.0%`** `[36.5, 45.0]` Bayes (`+16.0 pp`, exact McNemar `b=9, c=0, p=0.003906` vs. `Uncensored-ReAnchor`; `b=7, c=1, p=0.070313` vs. `Stale`, `1.6075×`) > `DrainGated-EWMA50` **`38.0%`** `[34.0, 41.5]` (`1.6438×`) > `Stale-BaselineMatch` **`36.5%`** `[33.0, 40.0]` (`1.6750×`) > `Uncensored-ReAnchor` exact **`25.0%`** Bayes at **`1.4937×`** total amortized cost (`bw 1.2937× + drain 0.1000× + reanchor 0.1000×`, **`−25.31%`** vs. `ObliviousRetry2` `2.0000×`, triple-dominating all stale and drain-gated regimes).
  - **Grade E (`ollama-qwen2.5-3b-drift-fallback-recal-2026-12-22T02-29-59`, `ffe08b30`, kairose iMac `qwen2.5:3b`, 1,102.6s):** `qwen2.5:3b` collapses to 1,000/1,000 constant-`C` predictions (`25.0%` `[25.0, 25.0]` across all 5 regimes), masking the real `+16.0 pp` Track B exact Bayes leak — directly validating why Track B exact Bayes is an indispensable soundness floor against small-LLM E2 blind spots.
