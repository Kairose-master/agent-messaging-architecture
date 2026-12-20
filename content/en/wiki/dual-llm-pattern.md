---
title: "Dual LLM Pattern"
slug: "dual-llm-pattern"
lang: "en"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents"]
---

# Dual LLM Pattern

> **Definition:** An architectural pattern separating a tool-capable Privileged LLM (seeing only trusted instructions) from a tool-less Quarantined LLM (processing untrusted external data) ([@willison2023]).

## Role in This Book
Serves in Chapter 5 as the foundational practical translation of [[biba|Biba]] integrity into LLM assistants, motivating [[camel|CaMeL]] and [[read-write-session-separation|read/write session separation]].

## Architectural Trade-Offs and Practical Pitfalls
Simple to implement, but security collapses if the privileged model dereferences and reasons over prose returned by the quarantined model instead of passing opaque symbolic handles.

## Related Chapters
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Entries
- [[indirect-prompt-injection]]
- [[camel]]
- [[read-write-session-separation]]
- [[biba]]

## References
[@willison2023]
