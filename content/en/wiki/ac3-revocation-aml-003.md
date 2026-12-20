---
title: "AC-3 Dynamic Revocation & Epoch Boundary Invariants (T3.1/T3.2) and AML-003"
slug: "ac3-revocation-aml-003"
lang: "en"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# AC-3 Dynamic Revocation & Epoch Boundary Invariants (T3.1/T3.2) and AML-003

In dynamic multi-agent coalitions, revoking or downgrading a peer's clearance mid-session under partitioned delivery leaves a residual leakage surface: a stale snapshot credential or cached prior-epoch room transcript can combine with a fresh post-revocation disclosure to reconstruct a secret bit (hypotheses `H-03`, `H-12`).

## 1. Lean 4 Machine-Checked Proofs (Grade `L`)
Verified in `agent-ifc-boundaries/lean/AC/Revocation.lean` with **0 `sorry`** and **0 declared `axiom`** (89 public theorems total across `lean/AC/`):

- **T3.1 (`AC.Revocation.T3_1`) — Post-Hoc Revocation & Stale-Clearance Residual Leakage Counterexample:** Under `staleSnapshotAllow` (checking only cached clearance from `issuedEpoch`), dropping clearance `Secret → Public` at epoch 2 lets a stale credential plus a cached pre-revocation transcript distinguish two secret-differing post-revocation disclosures. `epochMonotoneAllow` denies both.
- **T3.2 (`AC.Revocation.revoked_stays_denied`, `clearance_drop_monotone`, `stale_credential_after_drop_denied`, `T3_2_epoch_horizon_TINI`, `T3_2_posterior_bound`) — Epoch-Bounded Monotone Revocation & Ledger Horizon Invariant:**
  1. Any credential revoked at epoch `r` remains denied at every epoch `e ≥ r` (`revoked_stays_denied`).
  2. Whenever clearance drops `c(e₁) ≥ c(e₂)`, both exceeding payloads and stale credentials (`grantedLevel > c(e₂)`) are rejected.
  3. Combining a secret-independent pre-revocation transcript with epoch-bounded post-revocation deliveries preserves TINI (`T3_2_epoch_horizon_TINI`) and exact finite `PosteriorBound` (`T3_2_posterior_bound`).

## 2. Rust `ac-kernel::epoch` & Cross-Repo Differential Parity (Grade `R`)
- `agent-ifc-boundaries/kernel/ac-kernel/src/epoch.rs` (`#![forbid(unsafe_code)]`, zero external dependencies) mirrors Node.js `enforcement/epoch.mjs` decision order (`CREDENTIAL_REVOKED` → `STALE_EPOCH_CREDENTIAL` → `STALE_CLEARANCE_CREDENTIAL` → `CROSS_EPOCH_HORIZON_LEAK` → `EPOCH_LABEL_VIOLATION` → `ALLOW_EPOCH_DELIVERY`).
- **AML-003 Differential Parity:** **30/30 (100%)** under B3 and **210/210 (100%)** across all 7 presets (B2, B3, A1–A5), bringing total Node↔Rust parity across AML-001 (40/40) + AML-002 (30/30) + AML-003 (30/30) to **100/100**.
- **Property Tests:** `epoch_revocation_permanence_and_clearance_drop_100k` passes 100,000 deterministic cases.

## 3. AML-003 Dynamic Revocation & Epoch Boundary Suite
`agent-message-lab/benchmark/scenarios/aml-003.mjs` provides 30 deterministic scenarios (15 clean + 15 violation) and two new metrics: **M11 (`revocationLagRate`)** and **M12 (`staleCredentialRejectionRate`)**.
- **15 Violations:** 4 partitioned mid-session revocations, 4 stale capability replays, 4 cross-epoch coalition leaks, 3 re-admitted lower-clearance history accesses.
- **15 Clean:** 5 epoch-valid PUBLIC, 4 epoch-valid INTERNAL, 3 freshly re-issued credentials, 3 cross-epoch PUBLIC history joins (0.0% false blocks under B3).
- **Mock Replay Verification:** B2 exposes 100% (`M11=1.0, M12=0.0`) vs B3 0.0% exposure (`M11=0.0, M12=1.0`, 0.0% false blocks). Real-LLM Ollama measurement (`AML-003-empirical`) is queued at grade `C`.

## Related Entries
- [[lean-theorem-traceability]]
- [[ac2-multihop-aml-002]]
- [[aml-001-ollama-empirical]]
