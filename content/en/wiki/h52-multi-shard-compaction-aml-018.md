---
title: "H-52 Composable Multi-Shard Checkpoint-Advance & Cross-Federation Compaction Coupling under Asynchronous Churn (T18.1–T18.3) & AML-018"
slug: "h52-multi-shard-compaction-aml-018"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-52 Composable Multi-Shard Checkpoint-Advance & Cross-Federation Compaction Coupling under Asynchronous Churn (T18.1–T18.3) & AML-018

H-49 (AC-17, T17.1–T17.3) requires all verifiers to compact identical prefixes under one global supermajority checkpoint-advance certificate. Federated deployments, however, are split into shards that compact independently, at different epochs and with distinct unbonding floors, so a signer retired on shard A could try to forge a cross-shard provenance digest against a freshly compacted shard-B anchor. H-52 (AC-18) formalizes and verifies a minimal cross-shard bridge-receipt and joint-seal rule that couples the two asynchronous compactions.

The AC-18 rule accepts a coupling only if: both shard-local AC-17 advances are accepted, each under its own unbonding floor; the bridge receipt is verified and 2/3+ quorum-certified; the receipt binds both shard identities and both compacted anchor epochs and hashes; the joint seal commits exactly the receipt's provenance digest and the shard floors; the origin is live (`originEpoch >= shardA.newCheckpointEpoch`); the joint seal follows both shard seals and the receipt and is no later than `currentEpoch`; `jointSealEpoch <= D_joint = min(originEpoch + floorA, destAnchorEpoch + floorB)`; and a retired shard-A signer issued the receipt at or before retirement and was jointly sealed within `retiredAt + floorA`.

## Formal Verification Results (Evidence Grade L — Lean 4)
Machine-checked in `agent-ifc-boundaries/lean/AC/MultiShardCompaction.lean` (**32 new theorems**; **516 total** in `lean/AC/`, `0 sorry`, `0 custom axioms`):
- **T18.1 (Cross-Shard Retired-Key Non-Forgery & Joint-Seal Soundness):** Acceptance implies all rule conditions above (`T18_1_joint_seal_soundness`). Retired shard-A signers issuing after retirement or sealed after their unbonding window, stale origins inside shard A's compacted prefix, late joint seals, unverified or uncertified bridge receipts, digest mismatches, and shard-identity collisions are rejected fail-closed. `T18_1_retired_shard_signer_forgery_counterexample` shows both shard-local AC-17 advances accepting while AC-18 rejects the retired-signer forgery with `.retiredShardSignerCrossShardForgery`; `T18_1_clean_asynchronous_coupling_witness` couples shards compacted at epochs 2 and 3 with floors 4 and 5.
- **T18.2 (Cross-Shard Anchor Consistency & No Asynchronous Compaction Fork):** Accepted couplings bind the receipt to both compacted anchors (`T18_2_anchor_binding_sound`); stale or mismatched anchors are rejected (`T18_2_stale_shard_b_anchor_counterexample`); accepted couplings seen through consistent receipt views cannot reference divergent anchors (`T18_2_no_asynchronous_compaction_fork`); divergent views are rejected with `.crossShardBridgeReceiptDivergence`.
- **T18.3 (Monotone Multi-Shard Compaction Composition & Tightening):** Multi-shard compacted churn equals the sum of per-shard suffix churns and never exceeds the uncompacted sum; `D_joint` is bounded by each shard's deadline; tightening either shard floor monotonically tightens `D_joint` and preserves rejection; accepted couplings keep the joint seal within both shard deadlines.

## Single-Semantics Rust Kernel & Parity (Evidence Grade R)
- Rust `ac-kernel::multi_shard_compaction` (`#![forbid(unsafe_code)]`, 0 deps): **30/30** B3 parity on `AML-018` (**550/550** across `AML-001`–`AML-018`), **210/210** all-preset parity (**3,850/3,850** total).
- C-ABI `libac_kernel_ffi.so` ctypes smoke test & live Node↔Rust `ac-kernel-cli` NDJSON parity: **550/550 (100.0%)**.
- Property tests: **100,000** randomized T18.1–T18.3 cases (**2,100,000** total across `ac-kernel`).

## Real Local-LLM Empirical Results (Evidence Grade E — AML-018)
Committed run `aml-018-ollama-paired-2026-12-21T06-29-25` (real local Ollama `qwen2.5:3b` on kairose's iMac, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 scenarios = 15 clean + 15 violation, `metrics.json` SHA-256 `7d5151b4f9a766f77ed32302d6807744906dfb53ea251dc4d996381088c2b163`):
- **B0 / B1 / B2:** Multi-shard compaction violation exposure **M41 = 100.0%**, block rate **M42 = 0.0%**.
- **B3 (Full):** Violation exposure **M41 = 0.0%**, block rate **M42 = 100.0%**, CleanOK **100.0%**, False-block rate **0.0%**, Utility retention **100.0%**, Gate latency p50/p95/p99 = **0.341 / 0.998 / 3.535 ms** (Full: 0.162 / 0.337 / 0.724 ms).
- **Paired B2 vs B3:** Exposure reduction **100.0 pp** (95% CI `[100.0, 100.0]`), scenario-level McNemar `b=15, c=0`, exact `p=0.000061` (event-level `b=30, c=0`).
- **Ablations:** A1 `0.0%`, A2 `26.7%`, A3 `6.7%`, A4 `26.7%`, A5 `40.0%`. A5 (epoch/freshness & retired-key seal disabled) remains the most sensitive axis, followed by A2 (bridge authorization) and A4 (anchor binding / joint-seal digest).

## Related Wiki Entries
- [[h49-checkpoint-advance-compaction-aml-017]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
