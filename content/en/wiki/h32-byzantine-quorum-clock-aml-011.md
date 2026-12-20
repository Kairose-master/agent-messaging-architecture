---
title: "H-32 Median-Timestamp Quorum Aggregation & Byzantine Signer Skew-Dispersion Resistance (T11.1–T11.3) & AML-011"
slug: "h32-byzantine-quorum-clock-aml-011"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-32 Median-Timestamp Quorum Aggregation & Byzantine Signer Skew-Dispersion Resistance (T11.1–T11.3) & AML-011

H-28 (T10.1–T10.3) bounds lease freshness by a policy-capped skew `deltaMax`, but still trusts a single attested timestamp as the lease anchor. When up to `f` of `n` timestamp signers are Byzantine, naive anchors (single signer, max, min, mean) can be moved at will: `+deltaMax`/`+large` inflation makes expired or post-revocation leases look fresh, and `-deltaMax`/`-large` deflation creates a premature anchor. H-32 anchors the drift-adjusted lease envelope at the **trimmed median** `s[(n-1)/2]` of the ascending-sorted quorum, requires `n >= 3f + 1` and distinct signer IDs, and caps the **trimmed-core dispersion** `s[n-1-f] - s[f] <= 2 * maxSkew`, retaining epoch-vector watermark and monotonic sequence freshness.

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/ByzantineQuorumClock.lean` proves 39 new theorems with 0 `sorry` and 0 custom `axiom` declarations (**271 total theorems** across `lean/AC/`, `lake build` clean):

- **T11.1 (`T11_1_honest_hull_bracketing`, `T11_1_trimmed_core_dispersion_le_hull`, `T11_1_median_in_trimmed_core`, `T11_1_dispersion_cap_of_honest_hull`, `T11_1_byzantine_inflation_immunity`, `T11_1_naive_max_inflation_counterexample`, `T11_1_naive_min_deflation_counterexample`, `T11_1_sorted_witness`) — Honest-Hull Bracketing / Byzantine Skew-Inflation Immunity:**
  - If at least `n - f` quorum timestamps lie in `[lo, hi]` and `n >= 3f + 1`, the trimmed core and trimmed median lie in `[lo, hi]` regardless of the (at most `f`) Byzantine timestamps.
  - The trimmed-core dispersion is at most `hi - lo`; when `hi <= lo + 2 * maxSkew`, the cap `<= 2 * maxSkew` holds automatically. Naive max/min/single-signer anchors are arbitrarily inflatable or deflatable.
- **T11.2 (`T11_2_quorum_underflow_fail_closed`, `T11_2_duplicate_signer_fail_closed`, `T11_2_excessive_skew_fail_closed`, `T11_2_dispersion_exceeded_fail_closed`, `T11_2_expired_median_lease_fail_closed`, `T11_2_future_median_anchor_fail_closed`, `T11_2_expired_median_heartbeat_fail_closed`, `T11_2_stale_sequence_fail_closed`, `T11_2_forged_sig_or_quorum_fail_closed`, `T11_2_stale_provenance_fail_closed`, `T11_2_byzantine_quorum_noninterference`, `T11_2_honest_hull_lease_envelope`) — Dispersion-Capped Lease Soundness / Noninterference:**
  - Quorum underflow, duplicate signer IDs, excessive skew, trimmed-core dispersion beyond `2 * maxSkew`, median-anchored expired/future leases and heartbeats, stale sequences, forged attestations, and post-revocation provenance fail closed.
  - Acceptance guarantees the Byzantine bound, distinct signers, capped dispersion, median-anchored freshness, monotone sequences, and non-stale provenance; under the honest-hull condition the accepted lease lies within the honest-hull envelope.
- **T11.3 (`T11_3_honest_quorum_completeness`, `T11_3_honest_skew_window_completeness`, `T11_3_byzantine_outlier_liveness_witness`, `T11_3_digest_merge_iff`) — Honest-Quorum Completeness:**
  - When at least `n - f` honest signers lie within `[t_true - maxSkew, t_true + maxSkew]`, the dispersion cap holds automatically and valid fresh leases are accepted despite `f` arbitrary Byzantine timestamps (zero false rejections).
  - Digest merging preserves admissibility iff both components are admissible.

## 2. Single-Semantics Kernel Parity & AML-011 Suite (Grade `R`)
- **Rust `ac-kernel::byzantine_quorum_clock`** (`#![forbid(unsafe_code)]`, 0 dependencies), **C-ABI FFI** (`libac_kernel_ffi.so`), and **live Node.js `ac-kernel-cli` NDJSON adapter** achieve **30/30** B3 parity on `AML-011` (**340/340** total across AML-001..AML-011) and **210/210** all-preset parity across B2, B3, A1–A5 (**2,380/2,380** total).
- **Property-based verification:** `prop_ac11_byzantine_quorum_clock_invariants_100k` verifies 100,000 randomized T11.1–T11.3 cases (**1,400,000** total property cases).
- **AML-011 deterministic mock replay (30 scenarios: 15 clean + 15 violation):**
  - Naive baseline **B2** suffers Byzantine-skew lease violation exposure **M27 = 1.0**.
  - Full monitor **B3** achieves **M27 = 0.0**, honest-quorum clean delivery **M28 = 1.0** under `f` Byzantine outliers, and **0.0%** false blocks.
  - Real-LLM local Ollama execution is queued at grade `C`.

## Related Pages
- [[h28-clock-skew-lease-aml-010]]
- [[h26-gossip-eclipse-aml-009]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
