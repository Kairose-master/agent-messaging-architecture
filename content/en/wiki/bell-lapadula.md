---
title: "Bell–LaPadula Model"
slug: "bell-lapadula"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc","ch05-ifc-for-llm-agents"]
---

# Bell–LaPadula Model

> **Definition:** A formal multilevel confidentiality model enforcing the Simple Security Property (No Read Up) and the [[star-property|★-Property (No Write Down)]] ([@bell1976]).

## Role in This Book
Introduced in Chapter 4 as the canonical confidentiality model, then critically bounded in Chapter 5 between practical session-level enforcement and infeasible sentence-level LLM labeling ([@botark_i195]).

## Architectural Trade-Offs and Practical Pitfalls
Session-level No Write Down is deterministic and enforceable in the host runtime, whereas sentence-level labeling on free-form LLM prose breaks down because models cannot reliably self-classify leakage.

## Related Chapters
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Entries
- [[star-property]]
- [[biba]]
- [[lattice-model]]
- [[read-write-session-separation]]

## References
[@bell1976], [@botark_i195]
