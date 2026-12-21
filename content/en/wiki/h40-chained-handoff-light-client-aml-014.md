---
title: "H-40 Multi-Epoch Chained Handoff Compression & Light-Client Verification (T14.1–T14.3) & AML-014"
slug: "h40-chained-handoff-light-client-aml-014"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-40 Multi-Epoch Chained Handoff Compression & Light-Client Verification (T14.1–T14.3) & AML-014

H-39 (T13.1–T13.3) verifies a single epoch transition `e -> e+1`. When a light client or late-joining verifier anchored at a trusted epoch-`e_0` roster digest misses `k` intermediate rotations, replaying every raw signature costs `O(k*n)` verifications. Conversely, a naive light client that checks only the final link's new-quorum signature accepts anchor-spoofed chains, skipped epochs, broken digest links, and resurrected revoked signers. H-40 introduces **compressed multi-epoch chained handoff proofs** (`e_0 -> e_1 -> ... -> e_k`) where each compact link binds canonical roster digests, aggregated old/new quorum endorsements, strictly contiguous epoch steps `e_i -> e_i+1`, and an accumulated revocation/slashing digest—verified in `O(k)` link checks before authenticating the target epoch-`e_k` roster and delegating to the AC-12 quorum-clock lease monitor.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/ChainedHandoffLightClient.lean` proves 38 new theorems with 0 `sorry` and 0 custom `axiom` declarations (**385 total theorems** across `lean/AC/`, `lake build` clean):

- **T14.1 (`T14_1_chain_epoch_exact`, `T14_1_chain_revoked_monotone`, `T14_1_chain_revoked_link_persists`, `T14_1_anchor_mismatch_rejected`, `T14_1_non_contiguous_epoch_rejected`, `T14_1_broken_digest_link_rejected`, `T14_1_under_quorum_old_rejected`, `T14_1_under_quorum_new_rejected`, `T14_1_invalid_agg_sig_rejected`, `T14_1_revoked_signer_in_link_rejected`, `T14_1_equivocating_link_rejected`, `T14_1_revoked_signer_resurrection_impossible`, `T14_1_target_roster_digest_mismatch_rejected`, `T14_1_naive_light_client_forgery_witness`) — Multi-Epoch Chained Handoff Inductive Soundness & Anchor-to-Target Forgery Impossibility:**
  - Every valid `k`-link chain advances strictly by `1` per link (`finalEpoch = e_0 + k`) and preserves accumulated revocations monotonically so no previously or newly revoked signer can be resurrected into the target epoch-`e_k` roster.
  - Anchor mismatch, epoch skips/rollbacks, broken roster-digest links, under-quorum aggregated old/new endorsements, invalid aggregated signatures, revoked signers in compressed links, equivocating intermediate links, and target-roster digest mismatches all fail closed, whereas a constructive witness shows the naive light-client baseline accepts anchor-spoofed chains.
- **T14.2 (`T14_2_chainsConsistent_refl`, `T14_2_chainsConsistent_symm`, `T14_2_chainsConsistent_trans`, `T14_2_consistent_chains_agree_final_state`, `T14_2_chain_append_composition`, `T14_2_compressed_verification_cost_linear`, `T14_2_cross_verifier_chain_divergence_rejected`, `T14_2_cross_verifier_target_roster_and_median_agreement`) — Light-Client Cross-Verifier Target-Roster & Quorum-Median Agreement + Compression Equivalence:**
  - Chain consistency is an equivalence relation; consistent valid chains produce identical final `ChainState` and guarantee cross-verifier agreement on the authenticated target roster and quorum median.
  - Chain validity composes over concatenation and executes in exactly `O(k)` link checks independent of roster size `n`.
- **T14.3 (`T14_3_light_client_noninterference`, `T14_3_fail_closed_on_corrupted_chain`, `T14_3_fail_closed_on_stale_target_sample`, `T14_3_clean_multihop_completeness`, `T14_3_clean_3hop_witness`, `T14_3_digest_merge_iff`, `T14_3_partition_locality`) — Light-Client End-to-End Noninterference, Fail-Closed Monotonicity & Locality:**
  - Under joint light-client acceptance, every digest entry satisfies clearance/freshness, no revoked signer appears in the target roster, all samples come from active target-epoch signers with identical medians, zero equivocation, and fresh median-anchored leases.
  - Corrupted chains or stale target samples fail closed; honest multi-hop chains pass with zero false blocks (constructive 3-hop witness); digest merge equivalence and unrelated-principal partition locality hold.

## 2. Single-Semantics Kernel Parity & AML-014 Suite (Grade `R`)
- **Rust `ac-kernel::chained_handoff_light_client`** (`#![forbid(unsafe_code)]`, 0 dependencies), **C-ABI FFI** (`libac_kernel_ffi.so`), and **live Node.js `ac-kernel-cli` NDJSON adapter** achieve **30/30** B3 parity on `AML-014` (**430/430** total across AML-001..AML-014) and **210/210** all-preset parity across B2, B3, A1–A5 (**3,010/3,010** total).
- **Unit & property-based verification:** 5 module unit tests; `prop_ac14_chained_handoff_light_client_invariants_100k` verifies 100,000 randomized T14.1–T14.3 multi-hop cases (**1,700,000** total property cases).
- **AML-014 deterministic mock replay (30 scenarios: 15 clean + 15 violation, `k = 1..5` hops):**
  - Baselines **B0/B1/B2** suffer light-client chain forgery exposure **M33 = 1.0**.
  - Full monitor **B3** achieves **M33 = 0.0**, clean cross-verifier agreement & delivery **M34 = 1.0**, and **0.0%** false blocks.
  - Real-LLM local Ollama execution is queued at grade `C`.

## Related Pages
- [[h39-reconfigurable-quorum-clock-aml-013]]
- [[h34-equivocation-quorum-clock-aml-012]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
