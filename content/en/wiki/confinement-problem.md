---
title: "Confinement Problem"
slug: "confinement-problem"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Confinement Problem

> **Definition:** Lampson's classic problem of preventing an untrusted program from leaking sensitive inputs over legitimate, storage, or covert channels such as timing ([@lampson1973]).

## Role in This Book
Establishes in Chapters 4 and 9 why absolute noninterference is unrealistic for interactive agent rooms and why high-bandwidth channel closure must be paired with audit logs and budgets.

## Architectural Trade-Offs and Practical Pitfalls
Eliminating covert timing or cadence channels requires constant-rate padding that degrades interactive latency; most deployments focus on closing storage/legitimate leaks first.

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[information-flow-control]]
- [[causal-log]]
- [[bot-loop-prevention]]

## References
[@lampson1973]
