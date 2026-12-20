---
title: "Asbestos, HiStar, and Flume"
slug: "asbestos-histar-flume"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Asbestos, HiStar, and Flume

> **Definition:** Three landmark operating-system DIFC designs enforcing decentralized labels via event processes (Asbestos), a minimal kernel (HiStar), and a POSIX user-space reference monitor (Flume) ([@efstathopoulos2005], [@zeldovich2006], [@krohn2007]).

## Role in This Book
Provides Chapter 4's systems blueprint: treat the LLM as untrusted application logic and enforce information-flow boundaries inside a small, deterministic host runtime outside the model.

## Architectural Trade-Offs and Practical Pitfalls
Minimal-kernel designs minimize the TCB at high adoption cost; Flume-style user-space reference monitors fit existing agent stacks but require strict enforcement against bypass paths.

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[difc]]
- [[information-flow-control]]
- [[peer-room-isolation]]

## References
[@efstathopoulos2005], [@zeldovich2006], [@krohn2007]
