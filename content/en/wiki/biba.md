---
title: "Biba Integrity Model"
slug: "biba"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc","ch05-ifc-for-llm-agents"]
---

# Biba Integrity Model

> **Definition:** The mathematical dual of [[bell-lapadula|Bell–LaPadula]], enforcing data and control integrity via Simple Integrity (No Read Down) and the Integrity ★-Property (No Write Up) ([@biba1977]).

## Role in This Book
Underpins Chapters 4 and 5 as the formal principle blocking untrusted peer-room inputs from corrupting trusted local memory or invoking privileged local tools via [[indirect-prompt-injection|indirect prompt injection]].

## Architectural Trade-Offs and Practical Pitfalls
Strict No Read Down prevents reading external messages at all; practical systems instead isolate external readers in low-integrity sessions ([[peer-room-isolation|peer-room isolation]]) and enforce No Write Up.

## Related Chapters
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## Related Wiki Entries
- [[bell-lapadula]]
- [[indirect-prompt-injection]]
- [[dual-llm-pattern]]
- [[peer-room-isolation]]

## References
[@biba1977]
