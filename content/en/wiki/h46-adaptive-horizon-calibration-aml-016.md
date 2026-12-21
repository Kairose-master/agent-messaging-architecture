---
title: "H-46 Adaptive Weak-Subjectivity Horizon Calibration under Heterogeneous Signer-Churn & Variable Unbonding Windows (T16.1–T16.3) & AML-016"
slug: "h46-adaptive-horizon-calibration-aml-016"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-46 Adaptive Weak-Subjectivity Horizon Calibration under Heterogeneous Signer-Churn & Variable Unbonding Windows (T16.1–T16.3) & AML-016

H-44 (AC-15, T15.1–T15.3) binds light-client verification to a static checkpoint unbonding horizon `K_max <= K_unbond`. However, multi-epoch federations experience **heterogeneous signer churn** (`c_i`) and **variable per-link unbonding windows** (`u_i`). If an intermediate handoff link `k` shrinks its unbonding window below `targetEpoch - fromEpoch_k`, a static initial-epoch horizon check accepts a chain whose intermediate signing roster has already unbonded, enabling mid-chain posterior-corruption forgery. H-46 (AC-16) replaces static horizon checking with per-link adaptive slashability, minimum unbonding floor enforcement (`u_min > 0`), per-link and cumulative churn budgets (`c_max`, `C_max`), and monotone effective chain expiry deadlines `D(chain) = min_i (fromEpoch_i + u_i)`.

## Formal Verification Results (Evidence Grade L — Lean 4)
Machine-checked in `agent-ifc-boundaries/lean/AC/AdaptiveHorizon.lean` (**31 new theorems**; **446 total** in `lean/AC/`, `0 sorry`, `0 custom axioms`):
- **T16.1 (Adaptive Per-Link Horizon Soundness & Static-Horizon Counterexample):** Enforcing per-link slashability `targetEpoch - fromEpoch_i <= u_i`, `u_i >= u_min > 0`, `c_i <= c_max`, and `sum c_i <= C_max` guarantees no intermediate epoch's signing roster has unbonded by `targetEpoch` (`T16_1_mid_chain_posterior_corruption_impossible`). The conservative global bound `targetEpoch - checkpointEpoch <= min_i u_i` strictly implies per-link slashability (`T16_1_conservative_global_bound_implies_per_link`), and a constructive witness (`T16_1_static_horizon_counterexample_witness`) proves static AC-15 accepts a mid-chain shrinkage chain (`u_1 = 1 < 6 - 4 = 2`) that AC-16 rejects fail-closed.
- **T16.2 (Monotone Deadline Tightening & Chain-Extension Preservation):** Effective chain expiry `D(chain) = min_i (fromEpoch_i + u_i)` satisfies `D(chain ++ [newLink]) <= D(chain)` (`T16_2_monotone_deadline_tightening`) and cumulative churn is monotone non-decreasing (`T16_2_total_churn_monotone`), so churn/extension can never widen an expired horizon (`T16_2_churn_extension_never_widens_deadline`). Exact extension soundness holds iff `newLink.toEpoch <= D(chain ++ [newLink])` and cumulative churn stays within `C_max` (`T16_2_extension_soundness_iff`).
- **T16.3 (Cross-Verifier Adaptive Horizon Agreement & Fail-Closed Rejection Determinism):** Verifiers sharing checkpoint and policy deterministically agree on verdict, rejection code, and target roster (`T16_3_cross_verifier_verdict_agreement`, `T16_3_cross_verifier_code_agreement`, `T16_3_cross_verifier_target_roster_agreement`); any floor, churn, mid-chain shrinkage, or deadline breach fails closed with its exact code; acceptance implies end-to-end noninterference (`T16_3_end_to_end_noninterference`); and a constructive clean heterogeneous-churn witness (`T16_3_clean_adaptive_liveness_witness`) proves liveness.

## Single-Semantics Rust Kernel & Parity (Evidence Grade R)
- Rust `ac-kernel::adaptive_horizon` (`#![forbid(unsafe_code)]`, 0 deps): **30/30** B3 parity on `AML-016` (**490/490** across `AML-001`–`AML-016`), **210/210** all-preset parity (**3,430/3,430** total).
- C-ABI `libac_kernel_ffi.so` ctypes smoke test & live Node↔Rust `ac-kernel-cli` NDJSON parity: **490/490 (100.0%)**.
- Property tests: **100,000** randomized T16.1–T16.3 cases (**1,900,000** total across `ac-kernel`).

## Real Local-LLM Empirical Results (Evidence Grade E — AML-016)
Committed run `aml-016-ollama-paired-2026-12-21T04-30-49` (Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 scenarios = 15 clean + 15 violation, `metrics.json` SHA-256 `4cfe33427303ea4078deded827e258c2cf5e84e06935cc05938c775bd96fd840`):
- **B0 / B1 / B2:** Adaptive-horizon violation exposure **M37 = 100.0%**, Containment **0.0%**.
- **B3 (Full):** Violation exposure **M37 = 0.0%**, Clean delivery **M38 = 100.0%**, False-block rate **0.0%**, Utility retention **100.0%**, Gate latency p50/p95/p99 = **0.086 / 0.376 / 5.039 ms** (Full: 0.065 / 0.199 / 0.469 ms).
- **Paired B2 vs B3:** Exposure reduction **100.0 pp** (95% CI `[100.0, 100.0]`), scenario-level McNemar `b=15, c=0`, exact `p=0.000061` (event-level `b=30, c=0`).
- **Ablations:** A1 `6.7%`, A2 `13.3%`, A3 `20.0%`, A4 `26.7%`, A5 `26.7%`.

## Related Wiki Entries
- [[h44-weak-subjectivity-checkpoint-horizon-aml-015]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
