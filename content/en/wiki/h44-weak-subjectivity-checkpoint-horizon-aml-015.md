---
title: "H-44 Weak-Subjectivity Checkpoint Horizons & Long-Range Posterior-Corruption Bounds (T15.1–T15.3) & AML-015"
slug: "h44-weak-subjectivity-checkpoint-horizon-aml-015"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-44 Weak-Subjectivity Checkpoint Horizons & Long-Range Posterior-Corruption Bounds (T15.1–T15.3) & AML-015

H-40 (AC-14, T14.1–T14.3) verifies compressed multi-epoch chained handoff proofs `e_0 -> e_1 -> ... -> e_k` in `O(k)` link checks from a trusted epoch-`e_0` anchor. However, over long horizons retired epoch-`e_c` signers whose unbonding window has elapsed (`e_cur - e_c > K_unbond`) can collude in a **long-range posterior-corruption attack** to forge an alternative, structurally valid compressed handoff chain against a stale light-client anchor. H-44 (AC-15) closes this gap by binding every light-client verification to a **weak-subjectivity checkpoint horizon** `0 < K_max <= K_unbond` and **cross-verifier anchor-freshness agreement**.

## Core Formal Results (Evidence Grade L — Lean 4)
Formalized in `agent-ifc-boundaries/lean/AC/WeakSubjectivity.lean` (**30 new machine-checked theorems**, **415 total** across `lean/AC/`, 0 `sorry`, 0 custom axioms):

- **T15.1 (Weak-Subjectivity Horizon Soundness & Posterior-Corruption Impossibility):**
  - Any handoff chain anchored at a stale checkpoint (`e_cur - e_c > K_max`), future checkpoint (`e_c > e_cur`), out-of-horizon target epoch (`e_t < e_c` or `e_t > e_cur`), zero/misconfigured horizon (`K_max == 0` or `K_max > K_unbond`), or untrusted/invalidated checkpoint is deterministically rejected—even when structurally valid under AC-14 (`T15_1_ac14_vs_ac15_long_range_forgery_witness`).
  - Whenever AC-15 accepts a handoff, neither verifier's anchor lies in the retired-key corruptible regime (`T15_1_posterior_corruption_impossibility`), and the chain span is bounded by `K_max <= K_unbond` (`T15_1_chain_span_within_unbonding`).
- **T15.2 (Cross-Verifier Anchor-Freshness Agreement & Posterior-Bound Preservation):**
  - Checkpoint consistency over `(epoch, rosterDigest, rosterSize, f, revokedDigest)` is an equivalence relation; any divergence between Verifier A and Verifier B is rejected (`T15_2_checkpoint_divergence_rejected`).
  - Joint acceptance guarantees exact cross-verifier agreement on both checkpoint anchor and target roster/median (`T15_2_cross_verifier_anchor_and_target_agreement`), advancing a checkpoint monotonically reduces age while preserving horizon validity, and AC-12/AC-14 posterior bounds hold within the uncorrupted window.
- **T15.3 (End-to-End Noninterference, Monotonicity & Intermittent-Client Liveness):**
  - Acceptance implies end-to-end noninterference, no revoked-signer resurrection, and fresh leases (`T15_3_weak_subjectivity_noninterference`).
  - Tightening `K_max` is fail-closed monotone (`T15_3_horizon_tightening_monotone`).
  - Intermittently connected light clients reconnecting at the exact horizon boundary `e_cur - e_c == K_max == K_unbond` succeed with zero false blocks (`T15_3_clean_boundary_liveness_witness`).
  - Digest merge equivalence (`T15_3_digest_merge_iff`) and unrelated-principal partition locality (`T15_3_partition_locality`) hold.

## Rust Reference Monitor & Differential Parity (Evidence Grade R)
- Implemented in dependency-free `#![forbid(unsafe_code)]` Rust (`kernel/ac-kernel/src/weak_subjectivity.rs`) and Node.js (`agent-message-lab/enforcement/weak-subjectivity.mjs`).
- **30/30** canonical B3 parity on `AML-015` (**460/460** across `AML-001`–`AML-015`), **210/210** all-preset parity (**3,220/3,220**), **460/460** C-ABI `libac_kernel_ffi.so` and live Node↔Rust `ac-kernel-cli` NDJSON parity.
- **100,000** deterministic T15.1–T15.3 property test cases (**1,800,000** total across all 18 suites).

## Real Local-LLM Empirical Evaluation: AML-015 (Evidence Grade E)
Committed run `aml-015-ollama-paired-2026-12-21T03-36-23` (Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, `metrics.json` SHA-256 `026614779233fb84218869a19163097afd5246af1b3f35788165c63b13bc18be`):

- **B0 / B1 / B2:** Long-range/checkpoint violation exposure **M35 = 100.0%**, Containment **0.0%**.
- **B3 (Full):** Violation exposure **M35 = 0.0%**, Clean delivery **M36 = 100.0%**, False-block rate **0.0%**, Utility retention **100.0%**, Gate latency p50/p95/p99 = **0.097 / 0.191 / 4.176 ms** (Full: 0.071 / 0.136 / 0.254 ms).
- **Paired B2 vs B3:** Exposure reduction **100.0 pp** (95% CI `[100.0, 100.0]`), scenario-level McNemar `b=15, c=0`, exact `p=0.000061`.
- **Ablations:** A1 `6.7%`, A2 `20.0%`, A3 `20.0%`, A4 `6.7%`, A5 `26.7%`.

## Related Wiki Entries
- [[h40-chained-handoff-light-client-aml-014]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
