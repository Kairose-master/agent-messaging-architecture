---
title: "T2 Approval Gate"
slug: "t2-approval-gate"
lang: "en"
category: "Declassification & Audit"
chapters: ["ch05-ifc-for-llm-agents","ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# T2 Approval Gate

> **Definition:** A deterministic mediation boundary requiring explicit owner confirmation and hash-pinned payload immutability before irreversible external sends or confidentiality downgrades ([@sabelfeld2009], [@botark_i195]).

## Role in This Book
Models the trusted declassifier (the Where choke point) across Chapters 5, 6, and 8 for general AI gateways and cross-owner messaging. For a concrete code-and-test implementation, see [[universal-ai-gateway]].

## Architectural Trade-Offs and Practical Pitfalls
Prevents silent exfiltration if payload bytes and consulted sources are frozen at approval time, but triggers approval fatigue if over-invoked on routine zero-context messages.

## Related Chapters
- [[ch05-ifc-for-llm-agents]]
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[declassification]]
- [[owner-approval-gate]]
- [[read-write-session-separation]]
- [[causal-log]]
- [[universal-ai-gateway]]

## References
[@sabelfeld2009], [@botark_i195]
