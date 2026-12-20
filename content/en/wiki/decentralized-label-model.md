---
title: "Decentralized Label Model"
slug: "decentralized-label-model"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Decentralized Label Model

> **Definition:** A formal [[difc|DIFC]] label system attaching sets of owner-to-allowed-readers policies to values, preserving all owners' constraints upon combination ([@myers1997], [@myers2000]).

## Role in This Book
Grounds the owner-authority rule in Chapters 4 and 6: only a data owner—never an agent or counterparty—can relax their confidentiality policy.

## Architectural Trade-Offs and Practical Pitfalls
Combining multi-owner inputs quickly narrows the effective reader intersection; practical systems avoid entanglement by separating room context from private local context via [[peer-room-isolation|peer-room isolation]].

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[difc]]
- [[declassification]]
- [[owner-approval-gate]]

## References
[@myers1997], [@myers2000]
