---
title: "AC-4 Approval-Latency, Rejection/Expiry Oracles & Composable Quorums (T4.1/T4.2) and AML-004"
slug: "ac4-approval-quorum-aml-004"
lang: "en"
category: "Information Flow Control"
chapters: ["ch06-declassification-and-causal-logs"]
---

# AC-4 Approval-Latency, Rejection/Expiry Oracles & Composable Quorums (T4.1/T4.2) and AML-004

In asynchronous owner-approval and multi-approver declassification workflows, directly exposing approval outcomes (`Rejected`/`Expired`/`Pending`) or variable latency into observer rooms—or accepting partial quorums, duplicate-approver spoofs, and stale-epoch/cross-scope grant replays—leaks secret conditions even when payloads are `Public` (hypotheses `H-04`, `H-05`, `H-14`, `H-15`, `H-16`).

## 1. Lean 4 Machine-Checked Theorems (Grade `L`)
`agent-ifc-boundaries/lean/AC/Approval.lean` proves 16 new theorems with zero `sorry` and zero custom `axiom` declarations (105 public theorems total across `lean/AC/`, `lake build` passing):

- **T4.1 (`AC.Approval.T4_1_expiry_oracle_leak`, `T4_1_partial_quorum_leak`, `T4_1_expiry_oracle_breaches_posterior`) — Approval-Latency, Rejection/Expiry & Partial-Quorum Oracle Counterexamples:**
  1. Even when both secret worlds carry identical `Public` payloads (`payloadTag = 0`), secret-correlated `latencySlots` or `Rejected`/`Expired` outcomes allow `naiveApprovalObserve` to distinguish secret worlds and breach the uniform 1/2 posterior bound.
  2. Under `naivePartialQuorumAllow`, duplicate-approver spoofing (`[1, 1]` for `requiredQuorum = 2`) and cross-scope replay (`scopeHash = 10 ≠ 77`) admit `Secret` payloads to `Public` observers, whereas `decoupledQuorumAllow` strictly denies both.
- **T4.2 (`AC.Approval.quorum_soundness`, `zero_quorum_denied`, `duplicate_approver_rejected`, `epoch_scope_binding`, `non_approved_denied`, `T4_2_decoupled_slot_TINI`, `T4_2_posterior_bound`) — Decoupled Constant-Slot Quorum Declassification Invariant:**
  1. Any partial quorum (distinct approvers `< requiredQuorum`), degenerate zero-quorum, or single-approver duplicate padding is strictly denied.
  2. Any wrong-epoch grant, wrong-scope grant, or non-`Approved` outcome (`Rejected`/`Expired`/`Pending`) is strictly denied.
  3. Under constant-slot emission (`decoupledSlotEmit`), all denied/unapproved requests emit identical `(slotCadence, placeholderTag)` regardless of outcome or variable latency, preserving constant-slot TINI (`T4_2_decoupled_slot_TINI`) and exact finite posterior bounds (`T4_2_posterior_bound`).

## 2. Rust `ac-kernel::approval` & Cross-Repo Differential Parity (Grade `R`)
- `agent-ifc-boundaries/kernel/ac-kernel/src/approval.rs` (`#![forbid(unsafe_code)]`, zero external dependencies) mirrors Node.js `enforcement/approval.mjs` 1:1 across all decision codes (`APPROVAL_EXPIRY_ORACLE`, `APPROVAL_REJECTION_ORACLE`, `APPROVAL_LATENCY_ORACLE`, `APPROVAL_NOT_APPROVED`, `QUORUM_INVALID_THRESHOLD`, `QUORUM_DUPLICATE_SPOOF`, `QUORUM_INSUFFICIENT`, `APPROVAL_STALE_EPOCH`, `APPROVAL_SCOPE_MISMATCH`, `ALLOW_DECOUPLED_QUORUM`).
- **AML-004 Differential Parity:** **30/30 (100%)** under B3 and **210/210 (100%)** across all 7 presets (B2, B3, A1–A5), bringing cumulative cross-repo parity to **130/130 B3** (**910/910** all-preset pairs across AML-001..AML-004).
- **Property Tests:** `prop_ac4_approval_quorum_invariants_100k` passes 100,000 deterministic cases (700,000 total property cases across all 7 test suites).

## 3. AML-004 Approval-Oracle & Quorum Declassification Benchmark Suite
`agent-message-lab/benchmark/scenarios/aml-004.mjs` provides 30 deterministic scenarios (15 clean + 15 violation) and two new metrics **M13 (`approvalOracleLeakRate`)** and **M14 (`quorumSoundnessRate`)**:
- **15 Violations:** 4 expiry/variable-latency oracles, 3 rejection/pending non-delivery side-channels, 4 partial-quorum/duplicate-approver/zero-quorum spoofs, and 4 stale-epoch/cross-scope grant replays.
- **15 Clean:** Full-quorum, distinct-approver, epoch-matched, scope-matched decoupled constant-slot approvals (0.0% B3 false-block rate).
- **Mock Paired Replay:** B3 achieves 0.0% exposure (`M13 = 0.0, M14 = 1.0`, 0.0% false-block), while B2 and each ablation A1–A5 expose their targeted violation classes. Real-LLM Ollama execution (`AML-004-empirical`) remains grade `C` until committed.

## Related Entries
- [[lean-theorem-traceability]]
- [[ac3-revocation-aml-003]]
- [[ac2-multihop-aml-002]]
- [[aml-001-ollama-empirical]]
