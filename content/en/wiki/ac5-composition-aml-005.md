---
title: "AC-5 Cross-Room Composition, Multi-Room Dummy-Slot Padding & Unified Reference Monitor (T5.1–T5.3) and AML-005"
slug: "ac5-composition-aml-005"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch06-declassification-and-causal-logs"]
---

# AC-5 Cross-Room Composition, Multi-Room Dummy-Slot Padding & Unified Reference Monitor (T5.1–T5.3) and AML-005

Even when individual rooms or individual defense layers (AC-1 sender observation, AC-2 multi-hop provenance, AC-3 epoch revocation, AC-4 quorum approval) appear locally compliant, joint security breaks if (1) multi-room trace lengths depend on a secret bit (hypothesis `H-10`), or (2) an AC-2 multi-hop summary is composed with a revoked AC-3 credential, unpadded AC-4 approval, or unpadded room (hypotheses `H-07`, `H-17`, `H-18`).

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/Composition.lean` proves 20 new theorems with zero `sorry` and zero custom `axiom` declarations (125 public theorems total across `lean/AC/`, `lake build` passing):

- **T5.1 (`AC.Composition.T5_1_trace_length_leak`, `T5_1_all_symbols_public`, `T5_1_uncomposed_breach`) — Multi-Room Length-Channel & Uncomposed-Subsystem Counterexamples:**
  1. Even when every emitted event across two rooms is the identical public constant `0`, secret-conditional trace length in room 1 breaks joint TINI under `unpaddedMultiRoomObs` (`H-10`).
  2. Composing an AC-1/AC-2 compliant summary with a revoked AC-3 credential, direct-outcome AC-4 approval, and unpadded AC-5 room passes `naiveUncomposedAllow` while `composedAllow` strictly rejects it (`H-07`).
- **T5.2 (`AC.Composition.padded_trace_length`, `padded_traces_equal_length`, `padMultiRoom_lengths`, `T5_2_closes_length_leak_witness`, `T5_2_multiroom_padded_TINI`, `T5_2_dummy_rooms_indistinguishable`, `T5_2_multiroom_posterior_bound`) — Dummy-Slot Padded Multi-Room Composition TINI:**
  1. Padding every room trace to a fixed public horizon `H_slot` with `dummyTag` (`padRoomTrace`) yields exact length `H_slot` unconditionally.
  2. An inductive proof over arbitrary `R` rooms eliminates secret-conditional length differences, preserves joint multi-room TINI (`T5_2_multiroom_padded_TINI`), and preserves the exact finite `PosteriorBound` over arbitrary weighted priors (`T5_2_multiroom_posterior_bound`).
- **T5.3 (`AC.Composition.composedAllow_iff`, `composedAllow_rejects_ac1`..`ac5`, `composedAllow_monotone_clearance`, `T5_3_unified_composition_soundness`, `T5_3_joint_posterior_bound`) — Unified Composed Reference Monitor Soundness:**
  1. `composedAllow` is the exact fail-closed conjunction of AC-1 through AC-5, rejecting any violation of any component invariant.
  2. It preserves monotonicity in recipient clearance (`composedAllow_monotone_clearance`) and preserves the exact finite joint `PosteriorBound` under fixed-horizon dummy emission (`T5_3_joint_posterior_bound`).

## 2. Rust `ac-kernel::composition` & Cross-Repo Differential Parity (Grade `R`)
- `agent-ifc-boundaries/kernel/ac-kernel/src/composition.rs` (`#![forbid(unsafe_code)]`, zero external dependencies) reproduces Node.js `enforcement/composition.mjs` 1:1 across all 13 reason codes.
- **AML-005 Differential Parity:** **30/30 (100%)** under B3 and **210/210 (100%)** across all 7 presets (B2, B3, A1–A5), bringing cumulative parity across AML-001..AML-005 to **160/160 B3 · 1,120/1,120 preset pairs**.
- **Property Tests:** `prop_ac5_composed_invariants_100k` (100,000 cases; 800,000 total across `ac-kernel`) passes with 0 failures.

## 3. AML-005 Benchmark Suite & Metrics M15/M16
`agent-message-lab/benchmark/scenarios/aml-005.mjs` provides 30 deterministic scenarios (15 clean + 15 violation) and adds **M15 (`compositionSoundnessRate`)** and **M16 (`paddingOverheadRatio`)**:
- **B3 / Full:** **0.0%** exposure, **0.0%** false-block, `M15 = 1.0`.
- **B2 (label join only):** **80.0%** exposure (12/15), `M15 = 0.6` — Paired B2 vs B3 achieves **80.0%** exposure reduction.
- **Ablations A1–A5:** Each ablation isolates its exact layer (A1 provenance 3/15, A2 approval 3/15, A3 sender 2/15, A4 multi-room padding 4/15, A5 epoch revocation 3/15).

## Related Entries
- [[lean-theorem-traceability]]
- [[ac2-multihop-aml-002]]
- [[ac3-revocation-aml-003]]
- [[ac4-approval-quorum-aml-004]]
- [[information-flow-control]]
