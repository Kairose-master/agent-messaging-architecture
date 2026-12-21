---
title: "H-49 Verified Checkpoint-Advance & Sub-Chain Compaction under Sustained Churn-Budget Exhaustion (T17.1–T17.3) & AML-017"
slug: "h49-checkpoint-advance-compaction-aml-017"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-49 Verified Checkpoint-Advance & Sub-Chain Compaction under Sustained Churn-Budget Exhaustion (T17.1–T17.3) & AML-017

H-46 (AC-16, T16.1–T16.3) prevents mid-chain unbonding shrinkage by enforcing per-link expiry deadlines `D(chain) = min_i (fromEpoch_i + u_i)` and a cumulative signer-churn budget `sum_i c_i <= C_max`. However, long-lived federations eventually exhaust `C_max` or outlive the earliest prefix link's deadline even under completely benign churn. H-49 (AC-17) formalizes and verifies a minimal quorum-certified checkpoint-advance and sub-chain compaction rule that safely resets cumulative churn and re-anchors `D(suffix)` without reopening retired-key posterior corruption across compacted prefixes.

## Formal Verification Results (Evidence Grade L — Lean 4)
Machine-checked in `agent-ifc-boundaries/lean/AC/CheckpointAdvance.lean` (**38 new theorems**; **484 total** in `lean/AC/`, `0 sorry`, `0 custom axioms`):
- **T17.1 (Prefix-Verified Checkpoint Advance & Retired-Key Seal Soundness):** Any accepted compaction requires a non-empty prefix, a 2/3+ BFT supermajority advance certificate (`3 * t > 2 * n`, `sigs >= t`), explicit prefix verification (`prefixVerified = true`), prefix unbonding-floor and churn-budget satisfaction, tamper-evident `sealedPrefixChurn = totalChurn(prefix)`, strict monotonic epoch advance anchored to `priorAnchor`, and sealing at or before every prefix link's unbonding deadline (`certifiedAtEpoch <= linkDeadline l`). Unverified, uncertified, tampered, rolled-back, or post-unbonding compactions are rejected fail-closed (`T17_1_prefix_seal_prevents_posterior_corruption`, `T17_1_posterior_corruption_counterexample`).
- **T17.2 (Churn-Budget Renewal & Effective-Horizon Re-Anchoring Completeness):** Valid quorum-certified compaction resets cumulative churn strictly to `totalChurn(suffix)`, re-anchors the effective deadline strictly to `D(suffix) >= D(prefix ++ suffix)`, preserves per-link slashability across all suffix links, and inductively bounds active churn across unbounded multi-epoch renewal (`T17_2_multi_epoch_inductive_renewal`). Constructive witness `T17_2_sustained_churn_liveness_witness` proves uncompacted AC-16 rejects `prefix ++ suffix` under sustained churn (80 > 60 and expired prefix deadline) whereas compacted AC-17 accepts `suffix` with zero retired-key exposure.
- **T17.3 (Cross-Verifier Compaction Consistency & Tamper-Evident Advance Certificate Agreement):** Honest verifiers with consistent compaction inputs agree deterministically on compacted anchor, verdict, and rejection code (`T17_3_cross_verifier_agreement_sound`, `T17_3_deterministic_verdict_agreement`); any divergence in `compactedAnchorHash`, `prefixDigestHash`, `newCheckpointEpoch`, `sealedPrefixChurn`, prefix links, or suffix links triggers deterministic fail-closed rejection; joint acceptance implies end-to-end compaction noninterference (`T17_3_end_to_end_compaction_noninterference`, `T17_3_joint_code_ok_iff_allow`).

## Single-Semantics Rust Kernel & Parity (Evidence Grade R)
- Rust `ac-kernel::checkpoint_advance` (`#![forbid(unsafe_code)]`, 0 deps): **30/30** B3 parity on `AML-017` (**520/520** across `AML-001`–`AML-017`), **210/210** all-preset parity (**3,640/3,640** total).
- C-ABI `libac_kernel_ffi.so` ctypes smoke test & live Node↔Rust `ac-kernel-cli` NDJSON parity: **520/520 (100.0%)**.
- Property tests: **100,000** randomized T17.1–T17.3 cases (**2,000,000** total across `ac-kernel`).

## Real Local-LLM Empirical Results (Evidence Grade E — AML-017)
Committed run `aml-017-ollama-paired-2026-12-21T05-37-44` (Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 scenarios = 15 clean + 15 violation, `metrics.json` SHA-256 `3cfe89d3166b27daa99ad85b9c19e43dceced8285ffe8c8bf03327eceb783204`):
- **B0 / B1 / B2:** Checkpoint-advance / compaction violation exposure **M39 = 100.0%**, Containment **0.0%**.
- **B3 (Full):** Violation exposure **M39 = 0.0%**, Clean delivery **M40 = 100.0%**, False-block rate **0.0%**, Utility retention **100.0%**, Gate latency p50/p95/p99 = **0.125 / 0.286 / 2.325 ms** (Full: 0.097 / 0.247 / 0.403 ms).
- **Paired B2 vs B3:** Exposure reduction **100.0 pp** (95% CI `[100.0, 100.0]`), scenario-level McNemar `b=15, c=0`, exact `p=0.000061` (event-level `b=30, c=0`).
- **Ablations:** A1 `0.0%`, A2 `26.7%`, A3 `6.7%`, A4 `6.7%`, A5 `46.7%`.

## Related Wiki Entries
- [[h46-adaptive-horizon-calibration-aml-016]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
