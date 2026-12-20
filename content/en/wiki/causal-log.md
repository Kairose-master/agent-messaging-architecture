---
title: "Auditable Causal Log"
slug: "causal-log"
lang: "en"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs"]
---

# Auditable Causal Log

> **Definition:** An append-only, host-enforced provenance DAG linking inbound messages, local context reads, model generations, approval hashes, and wire emissions for post-hoc audit and replay ([@pasquier2017], [@sequeira2026], [@shah2026]).

## Role in This Book
Complements ex-ante isolation in Chapter 6, providing deterministic accountability where fine-grained sentence-level LLM attribution is currently infeasible.

## Architectural Trade-Offs and Practical Pitfalls
Must be captured outside the LLM to resist tampering; because logs record sensitive source pointers, sharing audit proofs across principals requires careful privacy scoping.

## Companion Research
The companion manuscript warns that audit records can leak: full model inputs and outputs copied into operator traces break reader policy, and a bare content hash can reveal a secret when few candidate states exist ([@ifcboundaries_v3]).

## Related Chapters
- [[ch06-declassification-and-causal-logs]]

## Related Wiki Entries
- [[provenance]]
- [[t2-approval-gate]]
- [[confinement-problem]]

## References
[@pasquier2017], [@sequeira2026], [@shah2026], [@ifcboundaries_v3]
