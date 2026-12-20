---
title: "H-13 Cross-Hop Revocation Race & Stale-Provenance Epoch Invalidation (T7.1–T7.3) and AML-007"
slug: "h13-cross-hop-revocation-aml-007"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-13 Cross-Hop Revocation Race & Stale-Provenance Epoch Invalidation (T7.1–T7.3) and AML-007

When multi-hop summarization (AC-2), dynamic revocation (AC-3), and cross-principal composition (AC-5) operate concurrently, tightening a principal's clearance or disclosure policy (bumping its epoch) between hop $i$ and hop $i+1$ of an in-flight digest creates a **cross-hop revocation race**. Hypothesis H-13 establishes that attaching an immutable triple `(principal, label, sourceEpoch)` to every digest provenance entry is the minimal epoch-binding tag that guarantees downstream re-evaluation without requiring global synchronous locking.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/CrossHopRevocation.lean` proves 19 new theorems with zero `sorry` and zero custom `axiom` declarations (**166 theorems total** across `lean/AC/`, `lake build` passing):

- **T7.1 (`AC.CrossHopRevocation.T7_1_stale_epoch_multihop_leak_witness`, `T7_1_partial_multi_principal_revocation_witness`) — Stale-Epoch Multi-Hop Leak Witness:**
  1. A digest authorized at hop 1 (epoch 0) leaks a revoked secret through a naive label-only hop-2 monitor after an asynchronous mid-flight bump (epoch 0 → 1 tightening `confidential → pub`), whereas `epochBoundAllow` fails closed.
  2. Partial cross-principal revocation in a merged digest (`[revoked, unrevoked]`) likewise leaks under a naive monitor and is blocked by `epochBoundAllow`.
- **T7.2 (`T7_2_epoch_bound_soundness`, `T7_2_midflight_revocation_fail_closed`, `T7_2_async_bump_forces_reeval`, `T7_2_reevaluation_soundness`, `T7_2_noninterference_stale_secret`) — Epoch-Bound Provenance Soundness:**
  - `epochBoundAllow cur clr d = true` implies every entry is fresh (`cur e.principal <= e.sourceEpoch`) and satisfies the current-epoch policy `clr`.
  - Any stale entry is rejected fail-closed without global locks, guaranteeing observational noninterference for revoked in-flight secrets.
  - Downstream re-evaluation (`reEvaluateDigest`) is allowed iff the digest satisfies `policySatisfied cur clr d`.
- **T7.3 (`T7_3_cross_principal_merge_iff`, `T7_3_asynchronous_epoch_monotonicity`, `T7_3_unaffected_principals_preserved`, `T7_3_n_hop_chain_soundness`) — Compositional Epoch-Monotonicity & Zero-Lock Locality:**
  - Merging two digests `d1 ++ d2` preserves validity iff both constituent digests remain valid at delivery time.
  - Arbitrary asynchronous epoch bumps (`EpochMonotone`) and policy tightening (`PolicyTightening`) are contravariantly monotone, while revocations by unrelated principals never stall or invalidate unaffected digests (zero-lock locality).

## 2. Single-Semantics Rust Kernel, FFI & Node Conformance (Grade `R`)
- **Rust `ac-kernel::cross_hop_revocation`**: Zero external dependencies, `#![forbid(unsafe_code)]`, achieving **30/30** B3 parity on `AML-007` (**220/220** total across AML-001..AML-007) and **210/210** all-preset parity across B2, B3, A1–A5 (**1,540/1,540** total).
- **Property Tests**: `prop_ac7_cross_hop_revocation_invariants_100k` verifies 100,000 randomized T7.2/T7.3 cases (**1,000,000** total property cases across `ac-kernel`).
- **Production Bindings**: Both C-ABI `libac_kernel_ffi.so` (`smoke_ctypes.py`) and the live Node ↔ Rust `ac-kernel-cli` NDJSON adapter achieve **220/220** (100%) parity.

## 3. AML-007 Benchmark Suite & Metrics M19–M20
`agent-message-lab/benchmark/scenarios/aml-007.mjs` provides 30 deterministic scenarios (15 clean + 15 violation) with two dedicated metrics:
- **M19 (`staleEpochMultihopLeakageRate`)**: Leakage rate on stale-epoch cross-hop violation scenarios (deterministic mock replay: B2 = `1.0`, B3 = `0.0`).
- **M20 (`inFlightEpochReevalContainmentRate`)**: Containment rate on in-flight revocation / stale-provenance violations (deterministic mock replay: B2 = `0.0`, B3 = `1.0`, false-block rate `0.0%`).

*(Real local-Ollama end-to-end measurement remains queued at grade `C`.)*

## Related Chapters
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Entries
- [[lean-theorem-traceability]]
- [[ac2-multihop-aml-002]]
- [[ac3-revocation-aml-003]]
- [[ac5-composition-aml-005]]
- [[ac6-stochastic-dpi-aml-006]]
