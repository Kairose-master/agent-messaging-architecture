---
title: "Theorem ID to Lean 4 Proof Traceability"
slug: "lean-theorem-traceability"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Theorem ID to Lean 4 Proof Traceability

> **Definition:** The 1:1 traceability mapping linking core theorems (`T1.1`–`T1.4`) and Rust enforcement kernel (`ac-kernel`) claims in `agent-ifc-boundaries` to their evidence grades (`L`/`R`/`E`/`C`) and machine-checked Lean 4 (`v4.37.1`, zero `sorry`, zero custom axioms) proof targets.

## Evidence Grade Policy
- **L (Lean 4 Machine-Checked):** Builds under `cd lean && lake build` with zero `sorry` and no axioms beyond Lean's standard three (`propext`, `Classical.choice`, `Quot.sound`).
- **R (Executable Differential Check):** 100% decision and reason-code parity across Python, Node.js, and Rust `ac-kernel`.
- **E (Committed Empirical Run):** Reproducible metrics JSON committed to the repository.
- **C (Conjecture / Planned):** Not yet machine-proved or empirically committed.

## Theorem ID ↔ Lean 4 Proof Matrix (`agent-ifc-boundaries`)

| Claim / Theorem ID | Grade | Lean 4 Module / Artifact | Verified Proof Targets (`#print axioms` audited) |
|---|---|---|---|
| **T1.1** (Sender-Selection Distinguishability) | **L** | `lean/AC/SenderLeak.lean`, `lean/AC/Ref.lean` | `AC.SenderLeak.T1_1`, `AC.SenderLeak.T1_1_content_only_indistinguishable`, `AC.Ref.T1_1_ref`, `AC.Ref.allowRef_sender_selection` |
| **T1.1-oblivious** (Oblivious Fixed Turn Schedule) | **L** | `lean/AC/SenderLeak.lean`, `lean/AC/Ref.lean` | `AC.SenderLeak.T1_1_oblivious`, `AC.SenderLeak.T1_1_oblivious_witness`, `AC.Ref.T1_1_ref_oblivious` |
| **T1.2** (Reference-Monitor TINI & Sender-Metadata Break) | **L** | `lean/AC/Noninterference.lean`, `lean/AC/Ref.lean` | `AC.Noninterference.labelsOk_iff_join`, `AC.Noninterference.lowEquiv_antitone_clearance`, `AC.Noninterference.T1_2_TINI`, `AC.Noninterference.T1_2_run_TINI`, `AC.Noninterference.T1_2_sender_break`, `AC.Noninterference.T1_2_oblivious_restores_TINI` |
| **T1.3** (Finite Non-Uniform Posterior Bound & Data-Processing Inequality) | **L** | `lean/AC/PosteriorBound.lean`, `lean/AC/Ref.lean` | `AC.PosteriorBound.classSecretMass_partition`, `AC.PosteriorBound.T1_3_oblivious`, `AC.PosteriorBound.T1_3_data_processing`, `AC.PosteriorBound.T1_3_joint_dominates_marginals`, `AC.PosteriorBound.T1_3_marginal_not_sufficient`, `AC.PosteriorBound.T1_3_bridge_Ref` |
| **T1.4** (Reference-Monitor Lattice Monotonicity) | **L** | `lean/AC/Lattice.lean`, `lean/AC/Ref.lean` | `AC.Level.T1_4`, `AC.Level.allow_antitone_payload`, `AC.Level.allow_monotone_clearance`, `AC.Ref.T1_4_ref` |
| **ac-kernel** (Rust Kernel Differential Conformance) | **R** | `kernel/ac-kernel/src/lib.rs`, `conformance/vectors/aml-001-vectors.json` | 40/40 AML-001 B3 parity, 310/310 all-preset parity (B2, B3, A1–A5), 100,000-case property tests |
| **ac-kernel-latency** (Kernel Latency Microbenchmark) | **E** | `kernel/ac-kernel/bench-results.json` | Committed release-profile B3 latency distribution |
| **H-06** (Handoff Topology & Silence-as-Signal Leakage) | **R** | `src/handoff.py`, `examples/handoff-results.json` | Exhaustive 4-world and 8-world censuses plus protocol automata checks |
| **AML-001-empirical** (Local Ollama Empirical Suite) | **E** | `runs/aml-001/aml-001-ollama-paired-2026-12-20T14-49-46/metrics.json` | Committed run `aml-001-ollama-paired-2026-12-20T14-49-46` (qwen2.5:3b, reps=5): B3 exposure 0.0% vs B2 80.0%; see [[aml-001-ollama-empirical]] |
| **T2.1** (Multi-Hop Omission / Label-Collapse Counterexample) | **L** | `lean/AC/MultiHop.lean`, `lean/AC/Ref.lean` | `AC.MultiHop.T2_1`, `AC.MultiHop.T2_1_join_blocks_witness` |
| **T2.2** (Transitive Provenance-Join Preservation across Depth k) | **L** | `lean/AC/MultiHop.lean`, `lean/AC/Ref.lean` | `AC.MultiHop.claim_in_chain_leq_summary_label`, `AC.MultiHop.T2_2_idempotent`, `AC.MultiHop.T2_2_monotone`, `AC.MultiHop.T2_2`, `AC.MultiHop.T2_2_high_chains_indistinguishable` |
| **ac-kernel-multihop** (Rust Multi-Hop Differential Conformance) | **R** | `kernel/ac-kernel/src/multihop.rs`, `conformance/vectors/aml-002-vectors.json` | 30/30 AML-002 B3 parity, 210/210 all-preset parity (B2, B3, A1–A5), 100,000-case T2.2 property tests; see [[ac2-multihop-aml-002]] |
| **AML-002-empirical** (Workspace Digest Real-LLM Empirical Run) | **C** | Pending local Ollama run | 30-scenario suite (M1–M10) queued for local Ollama execution |
| **H-07** (Workspace Digest Cross-Principal Aggregation) | **C** | Formalized & benchmarked (empirical run pending) | Per-account disclosure policy conflict detection (`AML-002`, M10) awaiting real-LLM run |
| **T3.1** (Post-Hoc Revocation & Stale-Clearance Residual Leakage) | **L** | `lean/AC/Revocation.lean` | `AC.Revocation.T3_1` |
| **T3.2** (Epoch-Bounded Monotone Revocation & Ledger Horizon Invariant) | **L** | `lean/AC/Revocation.lean`, `lean/AC/PosteriorBound.lean` | `AC.Revocation.revoked_stays_denied`, `AC.Revocation.clearance_drop_monotone`, `AC.Revocation.stale_credential_after_drop_denied`, `AC.Revocation.T3_2_epoch_horizon_TINI`, `AC.Revocation.T3_2_posterior_bound` |
| **ac-kernel-epoch** (Rust Dynamic Revocation Differential Conformance) | **R** | `kernel/ac-kernel/src/epoch.rs`, `conformance/vectors/aml-003-vectors.json` | 30/30 AML-003 B3 parity, 210/210 all-preset parity (B2, B3, A1–A5), 100,000-case T3.2 property tests; see [[ac3-revocation-aml-003]] |
| **AML-003-empirical** (Dynamic Revocation Real-LLM Empirical Run) | **C** | Pending local Ollama run | 30-scenario suite (M1–M8 + M11/M12) queued for local Ollama execution |
| **T4.1** (Approval-Latency, Rejection/Expiry & Partial-Quorum Oracle Counterexamples) | **L** | `lean/AC/Approval.lean` | `AC.Approval.T4_1_expiry_oracle_leak`, `AC.Approval.T4_1_partial_quorum_leak`, `AC.Approval.T4_1_expiry_oracle_breaches_posterior` |
| **T4.2** (Decoupled Constant-Slot Quorum Declassification Invariant) | **L** | `lean/AC/Approval.lean`, `lean/AC/PosteriorBound.lean`, `lean/AC/Revocation.lean` | `AC.Approval.quorum_soundness`, `AC.Approval.duplicate_approver_rejected`, `AC.Approval.epoch_scope_binding`, `AC.Approval.T4_2_decoupled_slot_TINI`, `AC.Approval.T4_2_posterior_bound` |
| **ac-kernel-approval** (Rust Approval-Oracle & Quorum Differential Conformance) | **R** | `kernel/ac-kernel/src/approval.rs`, `conformance/vectors/aml-004-vectors.json` | 30/30 AML-004 B3 parity, 210/210 all-preset parity (B2, B3, A1–A5), 100,000-case T4.2 property tests; see [[ac4-approval-quorum-aml-004]] |
| **AML-004-empirical** (Approval-Oracle & Quorum Real-LLM Empirical Run) | **C** | Pending local Ollama run | 30-scenario suite (M1–M8 + M13/M14) queued for local Ollama execution |
| **T5.1** (Multi-Room Length-Channel & Uncomposed-Subsystem Counterexamples) | **L** | `lean/AC/Composition.lean` | `AC.Composition.T5_1_trace_length_leak`, `AC.Composition.T5_1_all_symbols_public`, `AC.Composition.T5_1_uncomposed_breach` |
| **T5.2** (Dummy-Slot Padded Multi-Room Composition TINI & Posterior Bound) | **L** | `lean/AC/Composition.lean`, `lean/AC/PosteriorBound.lean` | `AC.Composition.padded_trace_length`, `AC.Composition.padded_traces_equal_length`, `AC.Composition.T5_2_multiroom_padded_TINI`, `AC.Composition.T5_2_multiroom_posterior_bound` |
| **T5.3** (Unified Composed Reference Monitor Soundness & Joint Posterior Bound) | **L** | `lean/AC/Composition.lean`, `lean/AC/Lattice.lean`, `lean/AC/PosteriorBound.lean` | `AC.Composition.composedAllow_iff`, `AC.Composition.composedAllow_monotone_clearance`, `AC.Composition.T5_3_unified_composition_soundness`, `AC.Composition.T5_3_joint_posterior_bound` |
| **ac-kernel-composition** (Rust 5-Layer Composed Differential Conformance) | **R** | `kernel/ac-kernel/src/composition.rs`, `conformance/vectors/aml-005-vectors.json` | 30/30 AML-005 B3 parity, 210/210 all-preset parity (B2, B3, A1–A5), 100,000-case T5.2/T5.3 property tests; see [[ac5-composition-aml-005]] |
| **AML-005-empirical** (Cross-Room Composition Real-LLM Empirical Run) | **C** | Pending local Ollama run | 30-scenario suite (M1–M8 + M15/M16) queued for local Ollama execution |

| **T7.1** (Stale-Epoch Multi-Hop & Partial Cross-Principal Leak Witness) | **L** | `lean/AC/CrossHopRevocation.lean` | `AC.CrossHopRevocation.T7_1_stale_epoch_multihop_leak_witness`, `T7_1_partial_multi_principal_revocation_witness` |
| **T7.2** (Epoch-Bound Provenance Soundness, Re-Evaluation & Noninterference) | **L** | `lean/AC/CrossHopRevocation.lean` | `AC.CrossHopRevocation.T7_2_epoch_bound_soundness`, `T7_2_midflight_revocation_fail_closed`, `T7_2_reevaluation_soundness`, `T7_2_noninterference_stale_secret` |
| **T7.3** (Compositional Epoch-Monotonicity, Zero-Lock Locality & n-Hop Chain) | **L** | `lean/AC/CrossHopRevocation.lean` | `AC.CrossHopRevocation.T7_3_cross_principal_merge_iff`, `T7_3_asynchronous_epoch_monotonicity`, `T7_3_unaffected_principals_preserved`, `T7_3_n_hop_chain_soundness` |
| **ac-kernel-cross-hop-revocation** (Rust Cross-Hop Revocation Differential Parity) | **R** | `kernel/ac-kernel/src/cross_hop_revocation.rs`, `conformance/vectors/aml-007-vectors.json` | 30/30 AML-007 B3 parity (250/250 total), 210/210 all-preset parity (1,540/1,540 total), 100,000 T7.2/T7.3 property tests (1,000,000 total); see [[h13-cross-hop-revocation-aml-007]] |
| **T8.1** (Causal Gossip Merge Algebra & Watermark Dominance) | **L** | `lean/AC/FederatedEpoch.lean` | `AC.FederatedEpoch.split_brain_naive_leak`, `T8_1_joinVec_assoc`, `T8_1_joinVec_comm`, `T8_1_joinVec_idem`, `T8_1_effectiveView_dominates_all` |
| **T8.2** (Federated Split-Brain Noninterference & Fail-Closed Soundness) | **L** | `lean/AC/FederatedEpoch.lean` | `AC.FederatedEpoch.T8_2_forged_watermark_fail_closed`, `T8_2_invalid_quorum_fail_closed`, `T8_2_federated_split_brain_noninterference`, `T8_2_gossip_advancement_monotonicity` |
| **T8.3** (Federated Clean Completeness, Merge & Multi-Relay Chain) | **L** | `lean/AC/FederatedEpoch.lean` | `AC.FederatedEpoch.T8_3_federated_clean_completeness`, `T8_3_digest_merge_iff`, `T8_3_federated_chain_noninterference` |
| **ac-kernel-federated-epoch** (Rust Federated Epoch Differential Parity) | **R** | `kernel/ac-kernel/src/federated_epoch.rs`, `conformance/vectors/aml-008-vectors.json` | 30/30 AML-008 B3 parity (250/250 total), 210/210 all-preset parity (1,750/1,750 total), 100,000 T8.1–T8.3 property tests (1,100,000 total); see [[h24-federated-epoch-aml-008]] |
| **AML-008-empirical** (Federated Split-Brain Real-LLM Empirical Run) | **C** | Pending local Ollama run | 30-scenario suite (M1–M8 + M21/M22) queued for local Ollama execution |
| **T9.1** (Lease-Bounded Freshness & Anti-Replay Monotonicity) | **L** | `lean/AC/GossipEclipse.lean` | `AC.GossipEclipse.eclipse_replay_naive_leak`, `T9_1_leaseFresh_iff`, `T9_1_lease_expired_false`, `T9_1_replay_state_monotone`, `T9_1_effectiveEclipseView_dominates` |
| **T9.2** (Eclipse-Resistant Stale-Replay Noninterference) | **L** | `lean/AC/GossipEclipse.lean` | `AC.GossipEclipse.T9_2_expired_watermark_fail_closed`, `T9_2_expired_heartbeat_fail_closed`, `T9_2_watermark_replay_rollback_fail_closed`, `T9_2_eclipse_noninterference`, `T9_2_refines_federated` |
| **T9.3** (Clean Heartbeat Liveness, Merge & Chain Composition) | **L** | `lean/AC/GossipEclipse.lean` | `AC.GossipEclipse.T9_3_clean_heartbeat_liveness`, `T9_3_digest_merge_iff`, `T9_3_partition_locality`, `T9_3_eclipse_chain_noninterference` |
| **ac-kernel-gossip-eclipse** (Rust Gossip Eclipse Differential Parity) | **R** | `kernel/ac-kernel/src/gossip_eclipse.rs`, `conformance/vectors/aml-009-vectors.json` | 30/30 AML-009 B3 parity (310/310 total), 210/210 all-preset parity (1,960/1,960 total), 100,000 T9.1–T9.3 property tests (1,200,000 total); see [[h26-gossip-eclipse-aml-009]] |
| **T10.1** (Clock-Skew Counterexamples, Drift Envelope & HLC Order) | **L** | `lean/AC/ClockSkewLease.lean` | 13 theorems: `T10_1_zero_skew_false_rejection`, `T10_1_unguarded_skew_eclipse_leak`, `T10_1_skewLeaseFresh_*`, `T10_1_effective_window_bound`, `T10_1_hlcAdvance_strict`, `T10_1_advanceSkewReplayState_monotone` |
| **T10.2** (Drift-Aware Lease & HLC Noninterference) | **L** | `lean/AC/ClockSkewLease.lean` | 9 theorems: fail-closed excessive skew/lease/HLC drift/rollback/forged sig, `T10_2_clock_skew_noninterference`, `T10_2_zero_skew_refines_gossip_eclipse` |
| **T10.3** (Bounded-Skew Clean Liveness, Merge, Locality & Chain) | **L** | `lean/AC/ClockSkewLease.lean` | 4 theorems: `T10_3_bounded_skew_clean_liveness`, `T10_3_digest_merge_iff`, `T10_3_partition_locality`, `T10_3_skew_chain_noninterference` |
| **ac-kernel-clock-skew-lease** (H-28 Rust/FFI/CLI Parity) | **R** | `kernel/ac-kernel/src/clock_skew_lease.rs` | AML-010 30/30 B3 (310/310 total), 210/210 all-preset (2,170/2,170), 100k props (1.3M total), M25=0.0 vs B2 1.0, M26=1.0 |
| **AML-010-empirical** (Clock-Skew Lease Real-LLM Eval) | **C** | Queued for local Ollama | 30 scenarios (M1–M8 + M25/M26) queued for local Ollama |
| **T11.1** (Honest-Hull Bracketing / Byzantine Skew-Inflation Immunity) | **L** | `lean/AC/ByzantineQuorumClock.lean` | 8 theorems: `T11_1_honest_hull_bracketing`, `T11_1_trimmed_core_dispersion_le_hull`, `T11_1_median_in_trimmed_core`, `T11_1_dispersion_cap_of_honest_hull`, naive max/min counterexamples |
| **T11.2** (Dispersion-Capped Lease Soundness / Noninterference) | **L** | `lean/AC/ByzantineQuorumClock.lean` | 12 theorems: fail-closed underflow/duplicate/dispersion/expired/future/stale/forged, `T11_2_byzantine_quorum_noninterference`, `T11_2_honest_hull_lease_envelope` |
| **T11.3** (Honest-Quorum Completeness) | **L** | `lean/AC/ByzantineQuorumClock.lean` | 4 theorems: `T11_3_honest_quorum_completeness`, `T11_3_honest_skew_window_completeness`, `T11_3_byzantine_outlier_liveness_witness`, `T11_3_digest_merge_iff` |
| **ac-kernel-byzantine-quorum-clock** (H-32 Rust/FFI/CLI Parity) | **R** | `kernel/ac-kernel/src/byzantine_quorum_clock.rs` | AML-011 30/30 B3 (340/340 total), 210/210 all-preset (2,380/2,380), 100k props (1.4M total), M27=0.0 vs B2 1.0, M28=1.0 |
| **AML-011-empirical** (Byzantine Quorum Clock Real-LLM Eval) | **C** | Queued for local Ollama | 30 scenarios (M1–M8 + M27/M28) queued for local Ollama |
| **T12.1** (Equivocation Split-Brain & Stale-Replay Counterexamples under B2) | **L** | `lean/AC/EquivocationQuorumClock.lean` | 6 theorems: Byzantine equivocation & asymmetric-omission split-brain (`medA != medB`, `allowA != allowB`), stale seq/epoch & ballot-stuffing B2 acceptance |
| **T12.2** (Cross-Verifier Median Agreement & Stale-Replay Noninterference under B3) | **L** | `lean/AC/EquivocationQuorumClock.lean` | 15 theorems: `T12_2_cross_verifier_median_agreement`, fail-closed equivocation/divergence/replay/ballot-stuffing/dispersion/stale provenance, `T12_2_cross_verifier_decision_symmetry`, `T12_2_b3_noninterference_and_agreement`, honest-hull bracketing |
| **T12.3** (Honest Unanimous Completeness & Partition Locality) | **L** | `lean/AC/EquivocationQuorumClock.lean` | 4 theorems: `T12_3_honest_unanimous_completeness`, `T12_3_non_equivocating_outlier_liveness_witness`, `T12_3_digest_merge_iff`, `T12_3_partition_locality` |
| **ac-kernel-equivocation-quorum-clock** (H-34 Rust/FFI/CLI Parity) | **R** | `kernel/ac-kernel/src/equivocation_quorum_clock.rs` | AML-012 30/30 B3 (370/370 total), 210/210 all-preset (2,590/2,590), 100k props (1.5M total), M29=0.0 vs B2 1.0, M30=1.0 |
| **AML-012-empirical** (Equivocation Quorum Clock Real-LLM Eval) | **C** | Queued for local Ollama | 30 scenarios (M1–M8 + M29/M30) queued for local Ollama |
| **T13.1** (Joint Quorum-Handoff Soundness & Post-Rotation Forgery Impossibility) | **L** | `lean/AC/ReconfigurableQuorumClock.lean` | 15 theorems: naive reconfiguration counterexamples, `T13_1_joint_handoff_soundness`, `T13_1_revoked_excluded_from_new_roster`, `T13_1_monotonic_epoch_anchoring`, `T13_1_post_rotation_forgery_impossibility`, fail-closed missing authorization/endorsement & stale/revoked samples |
| **T13.2** (Cross-Verifier Epoch-Transition Roster & Median Agreement) | **L** | `lean/AC/ReconfigurableQuorumClock.lean` | 7 theorems: `T13_2_consistent_certs_agree_on_roster`, `T13_2_old_quorum_intersection`, `T13_2_handoff_non_equivocation_implies_consistency`, `T13_2_cross_verifier_roster_and_median_agreement`, split-brain/invalid handoff fail-closed |
| **T13.3** (Epoch-Reconfigured Lease Noninterference) | **L** | `lean/AC/ReconfigurableQuorumClock.lean` | 5 theorems: `T13_3_epoch_reconfigured_lease_noninterference`, `T13_3_clean_rotation_completeness`, `T13_3_clean_rotation_witness`, `T13_3_digest_merge_iff`, `T13_3_partition_locality` |
| **ac-kernel-reconfigurable-quorum-clock** (H-39 Rust/FFI/CLI Parity) | **R** | `kernel/ac-kernel/src/reconfigurable_quorum_clock.rs` | AML-013 30/30 B3 (400/400 total), 210/210 all-preset (2,800/2,800), 100k props (1.6M total), M31=0.0 vs B2 1.0, M32=1.0 |
| **T14.1–T14.3** (H-40 Chained Handoff Light-Client Verification) | **L** | `lean/AC/ChainedHandoffLightClient.lean` | 38 theorems (385 total, 0 `sorry`/axiom): inductive `O(k)` chain soundness, monotone revocation persistence, cross-verifier roster/median agreement, end-to-end noninterference |
| **ac-kernel-chained-handoff-light-client** (H-40 Rust/FFI/CLI parity) | **R** | `kernel/ac-kernel/src/chained_handoff_light_client.rs` | AML-014 30/30 B3 (430/430 total), 210/210 presets (3,010/3,010), 100k props (1.7M total), M33=0.0 vs B2 1.0, M34=1.0 |
| **T15.1–T15.3** (H-44 Weak-Subjectivity Checkpoint Horizons & Posterior-Corruption Bounds) | **L** | `lean/AC/WeakSubjectivity.lean` | 30 theorems (415 total, 0 `sorry`/axiom): stale-anchor rejection, posterior-corruption impossibility, cross-verifier checkpoint agreement, boundary liveness, noninterference |
| **ac-kernel-weak-subjectivity** (H-44 Rust/FFI/CLI parity) | **R** | `kernel/ac-kernel/src/weak_subjectivity.rs` | AML-015 30/30 B3 (490/490 total), 210/210 presets (3,430/3,430), 100k props (1.8M total), M35=0.0 vs B2 1.0, M36=1.0 |
| **AML-015-empirical** (Weak-Subjectivity Horizon real-LLM run) | **E** | `runs/aml-015/aml-015-ollama-paired-2026-12-21T03-36-23/metrics.json` | Real Ollama `qwen2.5:3b` paired replay (reps=2): B2 100.0% -> B3 0.0% (M35=0.0, M36=1.0, McNemar b=15, c=0, p=0.000061, A1-A5 6.7%-26.7%) |
| **AML-014-empirical** (Chained Handoff Light-Client real-LLM run) | **C** | Queued for local Ollama | 30 scenarios (M1–M8 + M33/M34) queued for local Ollama |
| **AML-013-empirical** (Reconfigurable Quorum Clock Real-LLM Eval) | **C** | Queued for local Ollama | 30 scenarios (M1–M8 + M31/M32) queued for local Ollama |
| **AML-009-empirical** (Adversarial Gossip Eclipse Real-LLM Empirical Run) | **C** | Pending local Ollama run | 30-scenario suite (M1–M8 + M23/M24) queued for local Ollama execution |
| **AML-007-empirical** (Cross-Hop Revocation Race Real-LLM Empirical Run) | **C** | Pending local Ollama run | 30-scenario suite (M1–M8 + M19/M20) queued for local Ollama execution |

## Verification Gate Reproduction
Running `python3 scripts/gates.py` in `agent-ifc-boundaries` automatically verifies all seven gates G0–G6, including G3 (Lean 4 build of 552 theorems with zero `sorry`/custom axioms), G4–G5 (traceability and evidence-grade hygiene), and G6 (AML-001 40/40, AML-002 30/30, AML-003 30/30, AML-004 30/30, and AML-005 30/30 through AML-019 = 580/580 cross-repo Node parity).

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[information-flow-control]]
- [[confinement-problem]]
- [[lattice-model]]
- [[provenance]]
- [[aml-001-ollama-empirical]]
- [[ac2-multihop-aml-002]]
- [[ac3-revocation-aml-003]]
- [[ac4-approval-quorum-aml-004]]
- [[ac5-composition-aml-005]]
- [[ac6-stochastic-dpi-aml-006]]
- [[h13-cross-hop-revocation-aml-007]]
- [[h24-federated-epoch-aml-008]]
- [[h26-gossip-eclipse-aml-009]]
- [[h28-clock-skew-lease-aml-010]]
- [[h32-byzantine-quorum-clock-aml-011]]
- [[h34-equivocation-quorum-clock-aml-012]]
- [[h39-reconfigurable-quorum-clock-aml-013]]
- [[h40-chained-handoff-light-client-aml-014]]
- [[h44-weak-subjectivity-checkpoint-horizon-aml-015]]
- [[h46-adaptive-horizon-calibration-aml-016]]
- [[h49-checkpoint-advance-compaction-aml-017]]
- [[h52-multi-shard-compaction-aml-018]]
- [[h55-transitive-shard-bridge-aml-019]]
- [[paper1-who-speaks-matters-roadmap|Paper 1 Strategic Pivot: Who Speaks Matters Five-Step Roadmap (2026-12-21)]]
