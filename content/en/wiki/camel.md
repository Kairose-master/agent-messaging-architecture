---
title: "CaMeL"
slug: "camel"
lang: "en"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents"]
---

# CaMeL

> **Definition:** A prompt-injection defense architecture that compiles trusted user intent into restricted control-flow code while tracking capabilities (provenance and reader policies) over untrusted data values ([@debenedetti2025]).

## Role in This Book
Analyzed in Chapter 5 as the flagship runtime formalization of the [[dual-llm-pattern|Dual LLM pattern]], combining control/data separation with deterministic capability checks.

## Architectural Trade-Offs and Practical Pitfalls
Provides strong deterministic guarantees against exfiltration and control hijacking, at the cost of constraining open-ended tasks whose control flow must adapt dynamically to untrusted replies.

## Related Chapters
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Entries
- [[dual-llm-pattern]]
- [[fides]]
- [[indirect-prompt-injection]]

## References
[@debenedetti2025], [@debenedetti2024]
