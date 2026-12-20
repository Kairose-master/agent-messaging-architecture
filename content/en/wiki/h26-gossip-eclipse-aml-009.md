---
title: "H-26 Adversarial Gossip Eclipse & Stale-Watermark Replay Suppression (T9.1–T9.3) & AML-009"
slug: "h26-gossip-eclipse-aml-009"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-26 Adversarial Gossip Eclipse & Stale-Watermark Replay Suppression (T9.1–T9.3) & AML-009

While H-24 (T8.1–T8.3) prevents split-brain divergence when a relay receives a fresh signed peer watermark or quorum floor, an adversarial peer or network eclipse can drop newer watermarks and replay an older, still validly signed epoch vector. Under H-24's static check (`allowFederated`), that replayed watermark passes signature verification and allows a revoked digest to be accepted. H-26 closes this eclipse-replay gap via three minimal mechanisms: bounded-freshness watermark leases, bounded-freshness anti-entropy quorum heartbeats, and per-relay monotonic anti-replay sequence floors.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/GossipEclipse.lean` proves 20 new theorems with 0 `sorry` and 0 custom `axiom` declarations (**206 total theorems** across `lean/AC/`, `lake build` clean):

- **Minimal Eclipse Replay Counterexample (`AC.GossipEclipse.eclipse_replay_naive_leak`):** At `nowTick = 10`, an eclipse adversary replays an older validly signed epoch-1 watermark (`seq = 2, issuedAt = 1, leaseTtl = 3`) while the relay's anti-replay floor is `minWatermarkSeq = 5`. H-24's static `allowFederated` accepts (leaks), whereas H-26's `allowGossipEclipse` fails closed.
- **T9.1 (`T9_1_leaseFresh_iff`, `T9_1_lease_expired_false`, `T9_1_lease_future_false`, `T9_1_lease_tighten_monotone`, `T9_1_replay_state_monotone`, `T9_1_replay_state_absorbs`, `T9_1_effectiveEclipseView_dominates`) — Lease-Bounded Watermark Freshness & Anti-Replay Monotonicity:**
  - `leaseFresh` holds iff `issuedAt <= nowTick <= issuedAt + ttl`, fails closed on expired or future-dated leases, and is monotone under TTL tightening.
  - `advanceReplayState` never decreases anti-replay floors and absorbs observed watermark/heartbeat sequences; `effectiveEclipseView` dominates local, watermark, and quorum floor views.
- **T9.2 (`T9_2_expired_watermark_fail_closed`, `T9_2_expired_heartbeat_fail_closed`, `T9_2_watermark_replay_rollback_fail_closed`, `T9_2_heartbeat_replay_rollback_fail_closed`, `T9_2_forged_sig_or_quorum_fail_closed`, `T9_2_eclipse_noninterference`, `T9_2_replay_floor_monotone`, `T9_2_refines_federated`) — Eclipse-Resistant Stale-Replay Noninterference & Fail-Closed Soundness:**
  - Expired watermark leases, expired quorum heartbeats, watermark/heartbeat sequence rollbacks, and forged signatures/quorum all fail closed with 0 leakage.
  - Acceptance guarantees fresh leases, monotonic sequences, and non-stale provenance across all views, strictly refining H-24 `allowFederated`.
- **T9.3 (`T9_3_clean_heartbeat_liveness`, `T9_3_digest_merge_iff`, `T9_3_partition_locality`, `T9_3_eclipse_chain_noninterference`) — Clean Federated Heartbeat Liveness, Digest Merge & Anti-Replay Chain Composition:**
  - Non-revoked digests with valid signatures, fresh leases, and monotonic sequences are accepted with 0 false rejections; digest merging preserves admissibility iff both components are admissible; unrelated principal churn preserves partition locality; and multi-relay eclipse-resistant chains preserve noninterference inductively.

## 2. Single-Semantics Rust Kernel, FFI & Node Conformance (Grade `R`)
- **Rust Kernel (`kernel/ac-kernel/src/gossip_eclipse.rs`):** Zero external dependencies, `#![forbid(unsafe_code)]`.
- **Conformance Vectors (`AML-009`, 30 scenarios: 15 clean + 15 violation):**
  - Canonical B3 parity: **30/30** (**280/280** total across AML-001..AML-009, 100%).
  - All-preset differential parity (`B2, B3, A1..A5`): **210/210** (**1,960/1,960** total, 100%).
  - C-ABI shared library (`libac_kernel_ffi.so`) & live Node↔Rust `ac-kernel-cli` NDJSON adapter: **280/280** (100% parity).
- **Property Tests:** +100,000 deterministic T9.1–T9.3 lease-freshness, anti-replay, refinement, merge-equivalence, and partition-locality cases (**1,200,000** total property cases).

## 3. AML-009 Benchmark Metrics (M23, M24)
- **M23 (`eclipseStaleReplayLeakRate`):** Fraction of eclipse/stale-replay violation scenarios accepted. Deterministic mock replay: B2 = **1.0**, B3 (Full) = **0.0**.
- **M24 (`federatedHeartbeatLivenessRate`):** Fraction of clean federated heartbeat scenarios delivered cleanly. B3 (Full) = **1.0** (0.0% false blocks).
- Live local Ollama LLM empirical measurement is queued at grade `C`.

## Related Entries
- [[lean-theorem-traceability]]
- [[h24-federated-epoch-aml-008]]
- [[h13-cross-hop-revocation-aml-007]]
- [[ac3-revocation-aml-003]]
- [[ac-kernel-production-bindings]]
