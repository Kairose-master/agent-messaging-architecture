---
title: "H-28 Clock-Skew-Tolerant Bounded Leases & Drift-Aware Quorum Heartbeat Windows (T10.1–T10.3) & AML-010"
slug: "h28-clock-skew-lease-aml-010"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-28 Clock-Skew-Tolerant Bounded Leases & Drift-Aware Quorum Heartbeat Windows (T10.1–T10.3) & AML-010

While H-26 (T9.1–T9.3) eliminates indefinite stale-watermark replay under synchronized logical ticks, asynchronous federated relays experience bounded physical clock skew. Under H-26's zero-skew check (`issuedAt <= nowTick <= issuedAt + ttl`), an honest issuer whose clock runs ahead of the verifier within bounded skew `deltaMax` is falsely rejected. Conversely, unguarded skew tolerance (`deltaMax > maxSkew`) stretches the effective acceptance envelope beyond `ttl + 2 * maxSkew` and re-opens stale-watermark replay. H-28 closes this gap via policy-capped skew bounds, drift-adjusted lease & quorum heartbeat windows, and Hybrid Logical Clock (HLC) monotonic counters.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/ClockSkewLease.lean` proves 26 new theorems with 0 `sorry` and 0 custom `axiom` declarations (**232 total theorems** across `lean/AC/`, `lake build` clean):

- **T10.1 (`T10_1_zero_skew_false_rejection`, `T10_1_unguarded_skew_eclipse_leak`, `T10_1_skewLeaseFresh_iff`, `T10_1_skewLeaseFresh_zero_eq_leaseFresh`, `T10_1_skewLeaseFresh_expired_false`, `T10_1_skewLeaseFresh_future_false`, `T10_1_effective_window_bound`, `T10_1_hlcLe_refl`, `T10_1_hlcLe_trans`, `T10_1_hlcLt_implies_not_le`, `T10_1_hlcMax_dominates`, `T10_1_hlcAdvance_strict`, `T10_1_advanceSkewReplayState_monotone`) — Clock-Skew Counterexamples, Drift-Adjusted Lease Envelope & HLC Order Laws:**
  - Zero-skew H-26 falsely rejects honest bounded-drift relays (`T10_1_zero_skew_false_rejection`), whereas unguarded skew (`deltaMax > maxSkew`) re-opens stale-watermark replay (`T10_1_unguarded_skew_eclipse_leak`).
  - `skewLeaseFresh` characterizes `issuedAt <= nowTick + deltaMax ∧ nowTick <= issuedAt + ttl + deltaMax`, coincides with H-26 `leaseFresh` at `deltaMax = 0`, bounds the total acceptance span by `ttl + 2 * maxSkew`, and `hlcAdvance` / `advanceSkewReplayState` preserve strict HLC and sequence monotonicity.
- **T10.2 (`T10_2_excessive_skew_fail_closed`, `T10_2_expired_watermark_skew_fail_closed`, `T10_2_future_watermark_skew_fail_closed`, `T10_2_expired_heartbeat_skew_fail_closed`, `T10_2_hlc_drift_exceeded_fail_closed`, `T10_2_hlc_replay_rollback_fail_closed`, `T10_2_forged_sig_or_quorum_fail_closed`, `T10_2_clock_skew_noninterference`, `T10_2_zero_skew_refines_gossip_eclipse`) — Drift-Aware Lease & HLC Soundness / Noninterference:**
  - Excessive skew (`deltaMax > maxSkew`), expired or future-drifted watermark/heartbeat leases beyond `deltaMax`, out-of-bounds HLC physical drift, HLC logical/physical replay rollbacks, and forged signatures/quorum all fail closed with 0 leakage.
  - Acceptance guarantees policy-capped skew, bounded HLC drift, monotonic sequences & HLCs, and non-stale provenance, strictly refining H-26 `allowGossipEclipse` at `deltaMax = 0`.
- **T10.3 (`T10_3_bounded_skew_clean_liveness`, `T10_3_digest_merge_iff`, `T10_3_partition_locality`, `T10_3_skew_chain_noninterference`) — Bounded-Skew Clean Liveness, Digest Merge, Locality & Multi-Relay Chain Composition:**
  - Honest relays within `|clock_verifier - clock_issuer| <= deltaMax <= maxSkew` with valid attestations and monotonic HLCs are accepted with 0 false rejections.
  - Digest merging preserves admissibility iff both components are admissible; unrelated principal churn preserves partition locality; and multi-relay skew-tolerant gossip chains preserve noninterference inductively.

## 2. Single-Semantics Kernel Parity & AML-010 Suite (Grade `R`)
- **Rust `ac-kernel::clock_skew_lease`** (`#![forbid(unsafe_code)]`, 0 dependencies), **C-ABI FFI** (`libac_kernel_ffi.so`), and **live Node.js `ac-kernel-cli` NDJSON adapter** achieve **30/30** B3 parity on `AML-010` (**310/310** total across AML-001..AML-010) and **210/210** all-preset parity across B2, B3, A1–A5 (**2,170/2,170** total).
- **Property-based verification:** `prop_ac10_clock_skew_lease_invariants_100k` verifies 100,000 randomized T10.1–T10.3 cases (**1,300,000** total property cases).
- **AML-010 deterministic mock replay (30 scenarios: 15 clean + 15 violation):**
  - Naive baseline **B2** suffers skew/replay violation exposure **M25 = 1.0**.
  - Full monitor **B3** achieves **M25 = 0.0**, honest bounded-skew clean liveness **M26 = 1.0**, and **0.0%** false blocks.
  - Real-LLM local Ollama execution is queued at grade `C`.

## Related Pages
- [[h26-gossip-eclipse-aml-009]]
- [[h24-federated-epoch-aml-008]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
