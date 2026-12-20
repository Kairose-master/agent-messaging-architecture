---
title: "FIDES"
slug: "fides"
lang: "en"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents","ch06-declassification-and-causal-logs"]
---

# FIDES

> **Definition:** An IFC-backed agent security framework propagating confidentiality and integrity labels across planner and tool execution to block both prompt injection and secret leakage ([@costa2025]).

## Role in This Book
Demonstrates in Chapters 5 and 6 how classical [[information-flow-control|IFC]] label tracking can be integrated directly into modern LLM agent runtimes.

## Architectural Trade-Offs and Practical Pitfalls
Unifies confidentiality and integrity enforcement, but conservative label joins across multi-turn conversations risk label creep unless paired with explicit [[declassification|declassification]].

## Related Chapters
- [[ch05-ifc-for-llm-agents]]
- [[ch06-declassification-and-causal-logs]]

## Related Wiki Entries
- [[information-flow-control]]
- [[camel]]
- [[declassification]]

## References
[@costa2025]
