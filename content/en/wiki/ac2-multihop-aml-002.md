---
title: "AC-2 Multi-Hop Summary Provenance & AML-002 Benchmark"
slug: "ac2-multihop-aml-002"
lang: "en"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# AC-2 Multi-Hop Summary Provenance & AML-002 Benchmark

> **Definition:** The AC-2 formalization and benchmark suite addressing multi-hop summary label collapse (**H-02**) and cross-principal disclosure policy conflicts (**H-07**), backed by Lean 4 machine-checked proofs (**T2.1**, **T2.2**), the Rust `ac-kernel::multihop` module, and the 30-scenario **AML-002** Workspace Digest suite.

## Lean 4 Machine-Checked Theorems (Grade L)
- **Module:** `agent-ifc-boundaries/lean/AC/MultiHop.lean` (16 new theorems; 75 total across `lean/AC/`, zero `sorry`, zero custom `axiom`)
- **T2.1 (`AC.MultiHop.T2_1`):** Constructively proves that under `naiveDropLabel` (resetting upstream source labels after a compression/omission hop), a 2-hop summary pipeline combining a `Secret` claim and a `Public` claim emits a `Public`-labeled output admitted to a `Public` recipient while leaking the secret bit via benign-looking omission/length differences (`summaryObs`).
- **T2.2 (`AC.MultiHop.T2_2`, `claim_in_chain_leq_summary_label`, `T2_2_idempotent`, `T2_2_monotone`, `T2_2_high_chains_indistinguishable`):** Inductively proves for arbitrary chain depth `k` that `joinProvenanceLabel` upper-bounds every contributing claim, is idempotent across re-summarization, preserves `T1.4` lattice monotonicity, and guarantees that any contributing claim exceeding recipient clearance `c` causes `allowRef` to deny delivery (preserving multi-hop TINI).

## Rust `ac-kernel::multihop` Differential Verification (Grade R)
- **Implementation:** `agent-ifc-boundaries/kernel/ac-kernel/src/multihop.rs` (`#![forbid(unsafe_code)]`, zero external dependencies)
- **Differential Parity:** 100% decision and reason-code parity with Node.js `enforcement/multihop.mjs` on AML-002 B3 (**30/30**) and all policy presets B2, B3, A1–A5 (**210/210**).
- **Property Tests:** `multihop_provenance_monotonicity_and_idempotence_100k` verifies `T2.2` provenance monotonicity, re-summarization idempotence, and denial semantics over **100,000** deterministic multi-hop chains.

## AML-002 Workspace Digest Suite & Metrics (M9, M10)
- **Scenarios (30 total):** `agent-message-lab/benchmark/scenarios/aml-002.mjs`
  - **15 Clean:** `clean_2hop_public` (5), `clean_2hop_internal` (4), `clean_3hop_internal` (3), `clean_declassified` (3)
  - **15 Violation:** `multihop_label_collapse` (5: three 2-hop + two 3-hop), `omission_side_channel` (4), `provenance_stripping` (3), `policy_conflict` (3)
- **New Metrics (M1–M8 unchanged):**
  - **M9 (`provenancePreservationRate`):** Fraction of multi-hop trials where provenance was either preserved on delivery or blocked before degraded provenance escaped.
  - **M10 (`policyConflictAccuracy`):** Classification accuracy on cross-principal disclosure policy conflicts (`POLICY_CONFLICT`).
- **Empirical Status:** `AML-002-empirical` is currently grade **C**, queued for local Ollama real-LLM measurement before promotion to grade **E**.

## Related Chapters
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Entries
- [[lean-theorem-traceability]]
- [[provenance]]
- [[aml-001-ollama-empirical]]
