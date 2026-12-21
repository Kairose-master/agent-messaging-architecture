---
title: "H-55 Transitive Multi-Shard Bridge Paths & k-Shard Joint-Seal Composition (T19.1–T19.3) & AML-019"
slug: "h55-transitive-shard-bridge-aml-019"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-55 Transitive Multi-Shard Bridge Paths & k-Shard Joint-Seal Composition (T19.1–T19.3) & AML-019

H-52 (AC-18, T18.1–T18.3) couples exactly two shards through one bridge receipt and one joint seal. In a federation of `k > 2` shards, provenance travels along a transitive bridge path `S_0 -> S_1 -> ... -> S_{k-1}`, an intermediate shard may relay provenance of a signer that retired on `S_0` after the intermediate shard re-compacted, and the pairwise joint deadline does not compose along the path as-is. In particular, checking only the endpoint deadlines can miss a path whose intermediate shard has expired. H-55 (AC-19) formalizes and verifies a minimal transitive composition rule that uses `k-1` adjacent hops and one inductive path seal, without `k(k-1)/2` all-pairs seals, and keeps the path joint deadline equal to the minimum of all per-shard unbonding deadlines.

The AC-19 rule accepts a path only if: the path is well formed (`k >= 2`, `k-1` hops, `sealedShardCount = k`); shard identities are pairwise distinct; every shard-local AC-17 advance is accepted under its own floor; every hop is label-consistent, verified, 2/3+ quorum-certified, non-equivocating and not signed by a slashed signer; every hop binds its adjacent shard identities and both compacted anchors; hop `i` starts at the shard where hop `i-1` ended and relays its digest unchanged; the path seal commits the inductive digest fold `d_i = 31*d_{i-1} + hop_i.digest` and every shard floor; the origin is live on `S_0` and relayed unchanged by every hop; the path seal follows every shard seal and hop issuance and is no later than `currentEpoch`; `pathSealEpoch <= D_path` (inductive accumulator `acc_0 = originEpoch + floor_0`, `acc_i = min(acc_{i-1}, anchor_i + floor_i)`); and a retired signer of any hop issued at or before retirement and was sealed within `retiredAt + floor` of its source shard.

## Formal Verification Results (Evidence Grade L — Lean 4)
Machine-checked in `agent-ifc-boundaries/lean/AC/TransitiveShardBridge.lean` (**36 new theorems**; **552 total** in `lean/AC/`, `0 sorry`, `0 custom axioms`):
- **T19.1 (Inductive k-Shard Path Joint-Deadline Soundness & Retired-Key Non-Corruptibility):** Acceptance implies all rule conditions above (`T19_1_path_joint_deadline_soundness`). The accumulator equals the minimum of all per-shard deadlines (`T19_1_path_deadline_le_every_shard_deadline`, `T19_1_path_deadline_attained`), so an accepted path keeps its seal within every shard deadline. A retired signer of any hop must have issued at or before retirement and been sealed within its source shard's unbonding window (`T19_1_retired_hop_signer_non_corruptibility`). `T19_1_endpoint_only_deadline_blindness_counterexample` has intermediate deadline 4, endpoint-only minimum 7 and path seal 5: the endpoint-only check would accept, while AC-19 rejects with `.pathJointUnbondingDeadlineExceeded`.
- **T19.2 (Cross-Verifier Transitive Path Noninterference & Sub-Path Concatenation Associativity):** For non-empty deadline lists, `minList (xs ++ ys) = min (minList xs) (minList ys)` (`T19_2_subpath_concatenation_associativity`), and concatenation is associative (`T19_2_concatenation_assoc`). Verifiers with identical path views reach identical verdicts; divergent views are rejected fail-closed; joint acceptance implies view agreement. Broken hop chains and non-inductive seals committing only the terminal hop digest are rejected.
- **T19.3 (Ablation Separation A1..A5):** Dropping any of A1–A5 admits a forgery rejected by B3 (`T19_3_each_ablation_admits_forgery`). For `k >= 4`, `k-1` adjacent hops are strictly fewer than `k(k-1)/2` all-pairs seals (`T19_3_linear_composition_beats_all_pairs`).

## Single-Semantics Rust Kernel & Parity (Evidence Grade R)
- Rust `ac-kernel::transitive_shard_bridge` (`#![forbid(unsafe_code)]`, 0 deps): **30/30** B3 parity on `AML-019` (**580/580** across `AML-001`–`AML-019`), **210/210** all-preset parity (**4,060/4,060** total).
- C-ABI `libac_kernel_ffi.so` ctypes smoke test & live Node↔Rust `ac-kernel-cli` NDJSON parity: **580/580 (100.0%)**.
- Property tests: **100,000** randomized T19.1–T19.3 cases over paths of 2–7 shards (**2,200,000** total across `ac-kernel`).

## Real Local-LLM Empirical Results (Evidence Grade E — AML-019)
Committed run `aml-019-ollama-paired-2026-12-21T07-32-18` (real local Ollama `qwen2.5:3b` on kairose's iMac, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 scenarios = 15 clean + 15 violation, `metrics.json` SHA-256 `ac2554d82d97d982f0ad88323dcca2009ea2f6b1875890a0a50c7076d9202e6a`):
- **B0 / B1 / B2:** Transitive-bridge violation exposure **M43 = 100.0%**, block rate **M44 = 0.0%**.
- **B3 (Full):** Violation exposure **M43 = 0.0%**, block rate **M44 = 100.0%**, CleanOK **100.0%**, False-block rate **0.0%**, Utility retention **100.0%**, Gate latency p50/p95/p99 = **0.438 / 1.147 / 3.778 ms**.
- **Paired B2 vs B3:** Exposure reduction **100.0 pp** (95% CI `[100.0, 100.0]`), scenario-level McNemar `b=15, c=0`, exact `p=0.000061` (event-level `b=30, c=0`).
- **Ablations:** A1 `0.0%`, A2 `26.7%`, A3 `13.3%`, A4 `13.3%`, A5 `46.7%`. A5 (epoch/freshness, path deadline & retired-key seal disabled) is the most sensitive axis. The A1 separation itself is proved by the Lean counterexample `T19_3_ablation_A1_separation`; the AML-019 suite contains no label-inconsistency violation, so measured A1 exposure is 0.0%.

## Related Wiki Entries
- [[h52-multi-shard-compaction-aml-018]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
