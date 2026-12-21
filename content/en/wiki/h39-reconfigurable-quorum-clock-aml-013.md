---
title: "H-39 Dynamic Signer-Set Reconfiguration & Epoch-Transition Key-Rotation Soundness (T13.1–T13.3) & AML-013"
slug: "h39-reconfigurable-quorum-clock-aml-013"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-39 Dynamic Signer-Set Reconfiguration & Epoch-Transition Key-Rotation Soundness (T13.1–T13.3) & AML-013

H-34 (T12.1–T12.3) guarantees cross-verifier median agreement under a **fixed** quorum membership `n >= 3f+1` within `expectedEpoch`. When signers join, leave, rotate keys, or are revoked upon equivocation evidence across an epoch transition `e -> e+1`, a naive reconfiguration that trusts a new roster endorsed only by its own new quorum lets a compromised old-epoch signer forge a post-rotation roster, re-admit a revoked equivocator, roll the epoch back, or keep contributing post-rotation samples. H-39 requires a **joint handoff certificate** anchored at the trusted epoch-`e` roster: old-quorum authorization (distinct non-revoked anchor members, strict anchor majority and `>= 2*fOld+1`), new-quorum endorsement (distinct active new-roster members, strict new-roster majority and `>= 2*fNew+1`), monotonic anchoring (`toEpoch = anchorEpoch + 1`), evidence-backed revocations excluded from the active `e+1` roster, joint-observation consistency of both verifiers' certificates, and post-rotation samples only from active `e+1` members bound to epoch `e+1`, before delegating to the AC-12 monitor with the post-rotation fault bound.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/ReconfigurableQuorumClock.lean` proves 38 new theorems with 0 `sorry` and 0 custom `axiom` declarations (**347 total theorems** across `lean/AC/`, `lake build` clean):

- **T13.1 (`T13_1_forged_handoff_without_old_quorum_naive_accepts`, `T13_1_revoked_equivocator_readmitted_naive_accepts`, `T13_1_epoch_rollback_naive_accepts`, `T13_1_stale_revoked_signer_sample_naive_accepts`, `T13_1_stale_epoch_sample_naive_accepts`, `T13_1_split_brain_handoff_naive_accepts`, `T13_1_joint_handoff_soundness`, `T13_1_revoked_excluded_from_new_roster`, `T13_1_revocation_requires_equivocation_evidence`, `T13_1_monotonic_epoch_anchoring`, `T13_1_post_rotation_forgery_impossibility`, `T13_1_missing_old_quorum_fail_closed`, `T13_1_missing_new_endorsement_fail_closed`, `T13_1_stale_or_revoked_signer_sample_fail_closed`, `T13_1_stale_epoch_sample_fail_closed`) — Joint Quorum-Handoff Soundness & Post-Rotation Forgery Impossibility:**
  - Constructive witnesses show the naive new-quorum-only baseline accepts forged handoffs without old-quorum authorization, revoked-equivocator re-admission, epoch rollback, stale/revoked-signer and stale-epoch post-rotation samples, and split-brain handoffs.
  - Under B3 every accepted handoff carries old-quorum authorization and new-quorum endorsement, advances exactly `e -> e+1` from the trusted anchor, excludes revoked equivocators (evidence-backed revocations) from the active `e+1` roster, and every accepted sample of either verifier is from an active non-revoked `e+1` member bound to epoch `e+1`.
- **T13.2 (`T13_2_consistent_certs_agree_on_roster`, `T13_2_old_quorum_intersection`, `T13_2_handoff_non_equivocation_implies_consistency`, `T13_2_cross_verifier_roster_and_median_agreement`, `T13_2_split_brain_handoff_fail_closed`, `T13_2_invalid_handoff_fail_closed`, `T13_2_cross_verifier_cert_symmetry`) — Cross-Verifier Epoch-Transition Roster & Median Agreement:**
  - Consistent certificates agree on the canonical `e+1` roster, revocation set, `fNew` and target epoch.
  - The old-quorum authorizations of any two valid handoffs from the same epoch-`e` anchor intersect (strict-majority intersection), so handoff non-equivocation implies consistency.
  - Two honest verifiers accepting under joint observation agree on the active `e+1` roster, revocation set and quorum median; split-brain or invalid handoff certificates fail closed.
- **T13.3 (`T13_3_epoch_reconfigured_lease_noninterference`, `T13_3_clean_rotation_completeness`, `T13_3_clean_rotation_witness`, `T13_3_digest_merge_iff`, `T13_3_partition_locality`) — Epoch-Reconfigured Lease Noninterference:**
  - Under joint observation across epoch transitions, acceptance implies all samples are active-member and epoch-`e+1`-bound, both medians agree, no equivocation is present, the median lease is fresh, and every digest entry is admissible — so secret-dependent stale-epoch or revoked-signer samples cannot cause a digest leak.
  - Clean rotations are accepted (constructive witness); digest merge equivalence and unrelated-principal partition locality hold.

## 2. Single-Semantics Kernel Parity & AML-013 Suite (Grade `R`)
- **Rust `ac-kernel::reconfigurable_quorum_clock`** (`#![forbid(unsafe_code)]`, 0 dependencies), **C-ABI FFI** (`libac_kernel_ffi.so`), and **live Node.js `ac-kernel-cli` NDJSON adapter** achieve **30/30** B3 parity on `AML-013` (**400/400** total across AML-001..AML-013) and **210/210** all-preset parity across B2, B3, A1–A5 (**2,800/2,800** total).
- **Unit & property-based verification:** 5 module unit tests; `prop_ac13_reconfigurable_quorum_clock_invariants_100k` verifies 100,000 randomized T13.1–T13.3 cases (**1,600,000** total property cases).
- **AML-013 deterministic mock replay (30 scenarios: 15 clean + 15 violation):**
  - Baselines **B0/B1/B2** suffer reconfiguration-forgery violation exposure **M31 = 1.0**.
  - Full monitor **B3** achieves **M31 = 0.0**, clean epoch-rotation delivery **M32 = 1.0**, and **0.0%** false blocks.
  - Real-LLM local Ollama execution is queued at grade `C`.

## Related Pages
- [[h34-equivocation-quorum-clock-aml-012]]
- [[h32-byzantine-quorum-clock-aml-011]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
