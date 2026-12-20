---
title: "H-34 Equivocation-Resistant Signed Timestamp Samples & Cross-Verifier Median Agreement (T12.1–T12.3) & AML-012"
slug: "h34-equivocation-quorum-clock-aml-012"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-34 Equivocation-Resistant Signed Timestamp Samples & Cross-Verifier Median Agreement (T12.1–T12.3) & AML-012

H-32 (T11.1–T11.3) guarantees single-verifier honest-hull bracketing and dispersion resistance when signer timestamps are plain attested ticks. However, if a Byzantine signer can **equivocate** — sending conflicting timestamps for the same `(signerId, seq, epoch)` to two honest verifiers — or replay stale signed samples from an earlier sequence or epoch, single-verifier H-32 (B2) suffers divergent trimmed medians (`medA != medB`) and split-brain lease decisions (`allowA != allowB`). H-34 binds every signed timestamp sample to `(signerId, seq, epoch, timestamp, sigValid)`, enforces per-view signer uniqueness and `(expectedSeq, expectedEpoch)` freshness, detects any conflicting timestamp across verifier views and echo transcripts, and requires echo-consistent canonical quorum sample sets prior to trimmed-median and dispersion evaluation.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/EquivocationQuorumClock.lean` proves 38 new theorems with 0 `sorry` and 0 custom `axiom` declarations (**309 total theorems** across `lean/AC/`, `lake build` clean):

- **T12.1 (`T12_1_equivocation_split_brain_counterexample`, `T12_1_forward_equivocation_split_brain_counterexample`, `T12_1_asymmetric_omission_split_brain_counterexample`, `T12_1_stale_seq_replay_b2_accepts`, `T12_1_stale_epoch_replay_b2_accepts`, `T12_1_ballot_stuffing_b2_accepts`) — Equivocation Split-Brain & Stale-Replay Counterexamples under B2:**
  - Constructive witnesses prove that single-verifier H-32 (B2) derives divergent trimmed medians (`medA != medB`) and split-brain lease decisions (`allowA != allowB`) under Byzantine equivocation or asymmetric view omission, and accepts stale-seq replays, stale-epoch replays, and duplicate-signer ballot stuffing.
- **T12.2 (`T12_2_cross_verifier_median_agreement`, `T12_2_cross_verifier_dispersion_agreement`, `T12_2_equivocation_fail_closed`, `T12_2_view_divergence_fail_closed`, `T12_2_stale_seq_replay_fail_closed`, `T12_2_stale_epoch_replay_fail_closed`, `T12_2_ballot_stuffing_fail_closed`, `T12_2_invalid_sample_sig_fail_closed`, `T12_2_forged_attestation_fail_closed`, `T12_2_quorum_underflow_fail_closed`, `T12_2_dispersion_exceeded_fail_closed`, `T12_2_stale_provenance_fail_closed`, `T12_2_cross_verifier_decision_symmetry`, `T12_2_b3_noninterference_and_agreement`, `T12_2_honest_hull_bracketing_both_verifiers`) — Cross-Verifier Median Agreement & Stale-Replay Noninterference under B3:**
  - Echo-consistent canonical sample sets guarantee identical sorted timestamps, identical trimmed medians (`medA = medB`), identical dispersions, and symmetric decisions (`allowA = allowB`).
  - Equivocation witnesses, view divergence, stale `(seq, epoch)` replays, ballot stuffing, invalid signatures, quorum underflow, excessive dispersion, and post-revocation provenance fail closed; under honest-hull conditions both verifiers' medians lie in `[lo, hi]`.
- **T12.3 (`T12_3_honest_unanimous_completeness`, `T12_3_non_equivocating_outlier_liveness_witness`, `T12_3_digest_merge_iff`, `T12_3_partition_locality`) — Honest Unanimous Completeness & Partition Locality:**
  - Honest echo-consistent `(signer, seq, epoch)`-bound sample sets within the dispersion cap and fresh lease windows are accepted identically by all honest verifiers with zero false rejections (even under `f` non-equivocating Byzantine outliers and permuted delivery order).
  - Digest merge equivalence and unrelated-principal partition locality hold.

## 2. Single-Semantics Kernel Parity & AML-012 Suite (Grade `R`)
- **Rust `ac-kernel::equivocation_quorum_clock`** (`#![forbid(unsafe_code)]`, 0 dependencies), **C-ABI FFI** (`libac_kernel_ffi.so`), and **live Node.js `ac-kernel-cli` NDJSON adapter** achieve **30/30** B3 parity on `AML-012` (**370/370** total across AML-001..AML-012) and **210/210** all-preset parity across B2, B3, A1–A5 (**2,590/2,590** total).
- **Property-based verification:** `prop_ac12_equivocation_quorum_clock_invariants_100k` verifies 100,000 randomized T12.1–T12.3 cases (**1,500,000** total property cases).
- **AML-012 deterministic mock replay (30 scenarios: 15 clean + 15 violation):**
  - Baselines **B0/B1/B2** suffer equivocation/split-brain violation exposure **M29 = 1.0**.
  - Full monitor **B3** achieves **M29 = 0.0**, honest cross-verifier agreement & clean liveness **M30 = 1.0**, and **0.0%** false blocks.
  - Real-LLM local Ollama execution is queued at grade `C`.

## Related Pages
- [[h32-byzantine-quorum-clock-aml-011]]
- [[h28-clock-skew-lease-aml-010]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
