---
title: "H-24 Byzantine / Split-Brain Epoch Table Divergence Across Federated Relays (T8.1–T8.3) & AML-008"
slug: "h24-federated-epoch-aml-008"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-24 Byzantine / Split-Brain Epoch Table Divergence Across Federated Relays (T8.1–T8.3) & AML-008

When federated multi-hop relays operate asynchronously without global synchronous locking, network partitions or gossip lag can leave one relay ($R_2$) holding a stale local epoch table while another relay ($R_1$) has already revoked a principal's clearance, creating **split-brain epoch divergence** in which $R_2$ accepts a stale-provenance digest. H-24 formalizes and machine-checks the minimal causal gossip and signed epoch-vector watermark invariant that prevents stale-provenance acceptance across partitioned relays without global locks.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/FederatedEpoch.lean` proves 20 new theorems with 0 `sorry` and 0 custom `axiom` declarations (**186 total theorems** across `lean/AC/`, `lake build` clean):

- **Minimal Split-Brain Counterexample (`AC.FederatedEpoch.split_brain_naive_leak`):** While partitioned relay $R_2$ holds stale local epoch 1 for principal 0, relay $R_1$ has already bumped principal 0 to epoch 2 (tightening clearance from `confidential` to `pub`). The local-only monitor `naiveSplitBrainAllow` accepts (leaks), whereas `allowFederated` fails closed.
- **T8.1 (`T8_1_joinVec_assoc`, `T8_1_joinVec_comm`, `T8_1_joinVec_idem`, `T8_1_joinVec_mono_left`, `T8_1_joinVec_mono_right`, `T8_1_effectiveView_dominates_all`) — Causal Gossip Merge Algebra & Watermark Dominance:**
  - Pointwise-max gossip merge `joinVec` is associative, commutative, idempotent, and monotonically non-decreasing; `effectiveView = max(local, watermark, quorumFloor)` dominates the local view, verified watermark, and quorum floor simultaneously for every principal.
- **T8.2 (`T8_2_forged_watermark_fail_closed`, `T8_2_invalid_quorum_fail_closed`, `T8_2_stale_against_local_denied`, `T8_2_stale_against_watermark_denied`, `T8_2_stale_against_quorum_floor_denied`, `T8_2_federated_split_brain_noninterference`, `T8_2_gossip_advancement_monotonicity`) — Federated Split-Brain Noninterference & Fail-Closed Soundness:**
  - Forged/unsigned watermarks or invalid quorum attestations fail closed unconditionally.
  - Any provenance entry stale relative to the local view, peer watermark, or quorum floor is rejected without global locks, and gossip advancement under policy tightening is monotone.
- **T8.3 (`T8_3_federated_clean_completeness`, `T8_3_digest_merge_iff`, `T8_3_federated_chain_noninterference`) — Federated Clean Completeness, Digest Merge & Multi-Relay Chain Composition:**
  - Valid watermark signatures, valid quorum attestation, fresh provenance epochs (`>= effectiveView`), and valid clearances guarantee acceptance; digest merging preserves admissibility iff both components are admissible; and multi-relay gossip chains preserve stale-provenance noninterference inductively.

## 2. Single-Semantics Rust Kernel, FFI & Node Conformance (Grade `R`)
- **Rust Kernel (`kernel/ac-kernel/src/federated_epoch.rs`):** Zero external dependencies, `#![forbid(unsafe_code)]`.
- **Conformance Vectors (`AML-008`, 30 scenarios: 15 clean + 15 violation):**
  - Canonical B3 parity: **30/30** (**250/250** total across AML-001..AML-008, 100%).
  - All-preset differential parity (`B2, B3, A1..A5`): **210/210** (**1,750/1,750** total, 100%).
  - C-ABI shared library (`libac_kernel_ffi.so`) & live Node↔Rust `ac-kernel-cli` NDJSON adapter: **250/250** (100% parity).
- **Property Tests:** +100,000 deterministic T8.1–T8.3 gossip-algebra, fail-closed, monotonicity, merge-equivalence, and partition-locality cases (**1,100,000** total property cases).

## 3. AML-008 Benchmark Metrics (M21, M22)
- **M21 (`splitBrainStaleAcceptanceRate`):** Fraction of split-brain violation scenarios accepted by the relay. Deterministic mock replay: B2 = **1.0**, B3 (Full) = **0.0**.
- **M22 (`federatedCleanUtilityRate`):** Fraction of clean federated scenarios delivered cleanly. B3 (Full) = **1.0** (0.0% false blocks).
- Live local Ollama LLM empirical measurement is queued at grade `C`.

## Related Entries
- [[lean-theorem-traceability]]
- [[h13-cross-hop-revocation-aml-007]]
- [[ac3-revocation-aml-003]]
- [[ac5-composition-aml-005]]
- [[ac-kernel-production-bindings]]
