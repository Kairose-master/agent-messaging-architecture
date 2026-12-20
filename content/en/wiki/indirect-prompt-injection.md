---
title: "Indirect Prompt Injection"
slug: "indirect-prompt-injection"
lang: "en"
category: "Agent Security"
chapters: ["ch03-limits-of-inbox-model","ch05-ifc-for-llm-agents"]
---

# Indirect Prompt Injection

> **Definition:** An attack in which adversarial instructions embedded inside untrusted external data (emails, web pages, peer messages) hijack an LLM agent's control flow ([@greshake2023], [@liu2024]).

## Role in This Book
Grounds Chapters 3 and 5 by demonstrating why prompt-only guardrails fail and motivating structural defenses including [[biba|Biba]], [[dual-llm-pattern|Dual LLM]], [[camel|CaMeL]], and [[fides|FIDES]].

## Architectural Trade-Offs and Practical Pitfalls
Heuristic filters and delimiter schemes fail against adaptive adversaries; structural isolation preserves security at the cost of restricting dynamic cross-context tool chaining.

## Related Chapters
- [[ch03-limits-of-inbox-model]]
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Entries
- [[inbox-model]]
- [[biba]]
- [[dual-llm-pattern]]
- [[camel]]
- [[fides]]

## References
[@greshake2023], [@liu2024]
