---
title: "General Lean 4 TINI ⇔ Oblivious Sender Schedule Theorem (T1.5) & Paper 1/Paper 2 Separation"
slug: "general-tini-paper1-separation"
lang: "en"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# General Lean 4 TINI ⇔ Oblivious Sender Schedule Theorem (T1.5) & Paper 1/Paper 2 Separation

> **Definition:** Summary of the general necessary-and-sufficient Lean 4 theorem **T1.5 (`AC.GeneralTINI`, Evidence Grade L)** and the **Paper 1 (12–13 pages) / Paper 2 (Extended Technical Report)** structural separation committed in `agent-ifc-boundaries` at `048e84d`.

## 1. General Necessary & Sufficient Theorem `T1.5` (`lean/AC/GeneralTINI.lean`, Grade L)

Eliminating fixed 4-world `decide` enumeration, `AC.GeneralTINI` verifies **18 new theorems** (bringing `lean/AC/` to **570 theorems**, `0 sorry`, `0 custom axiom`, `0 decide`, `G3` pass) universally quantified over arbitrary secret `S`, principal `P`, payload `M`, label `L`, clearance `C`, policy `allowed : L → C → Bool`, and arbitrary-length finite traces `List (RoomStep P L M)`:

- **General Necessary & Sufficient Characterization (`T1_general_tini_iff_oblivious_sender`)**: Under `PayloadTINI`, sender-visible multi-principal `RoomTINI` holds **if and only if** `ObliviousSenderSchedule` holds.
- **Unconditional & Multi-Owner Corollaries**: `T1_general_tini_iff_payload_and_oblivious`, `T1_multi_owner_tini_iff_oblivious_sender`.
- **Arbitrary-Length Composition & Induction**: `T1_prefix_extension_preserves_tini`, `T1_high_interleaving_invariant`, `T1_oblivious_scheduler_inductive_tini` (structural induction over `n : Nat` turns).
- **Zero-Byte Payload Counterexample**: `T1_constant_payload_sender_leak`, `T1_general_counterexample_at_index`.
- **Quantitative Posterior Preservation & Strict Partitioning**: `T1_oblivious_posterior_equals_prior` (posterior equals prior for any finite prior `μ`) and `T1_sender_leak_strict_partition` (singleton posterior certainty `1` when distinct senders split identical payloads).

## 2. Paper 1 / Paper 2 Structural Separation & Verified Bibliography

- **Paper 1 (`paper/manuscript.{ko,en}.md`)**: *Who Speaks Matters* (12–13p target, KO 415 lines / EN 387 lines), focused on sender-selection leakage, `T1.5` + core `T1.1–T6` (L), Rust `ac-kernel` parity & `p50 = 2.047 μs` latency (R), and non-circular AML-001 (`dd5587f`) + Water-Droplet E1/E2/E3 (`ecfc1b1`) real-LLM results (E).
- **Paper 2 / Extended Technical Report (`paper/extended-technical-report.{ko,en}.md`)**: Archives `H-24–H-55` federated/quorum/shard extensions cleanly outside Paper 1.
- **Verified Bibliography (`paper/references.bib`)**: Merged 15 new verified entries (Agenra, Pandey et al., Dineen et al., Chen, Dangol, Kenthapadi 2005, LEANGUARD, Gregory et al., etc.) with zero duplicates (86 total entries; LLMbda `S57`, SICC `S62`, Kenthapadi 2013 `S63` preserved).
- **CI Gates**: `G0–G6` 7/7 pass at `agent-ifc-boundaries` `048e84d`.
