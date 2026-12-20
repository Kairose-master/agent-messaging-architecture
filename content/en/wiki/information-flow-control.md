---
title: "Information Flow Control"
slug: "information-flow-control"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Information Flow Control

> **Definition:** A security paradigm governing end-to-end propagation of information across reads and writes using security labels and flow policies rather than isolated access checks ([@denning1976], [@sabelfeld2003]).

## Role in This Book
Provides the theoretical spine for Chapters 4–6, unifying [[bell-lapadula|BLP]], [[biba|Biba]], [[difc|DIFC]], and [[fides|FIDES]] to solve combined read+write leakage that ACLs miss.

## Architectural Trade-Offs and Practical Pitfalls
Enforces strong end-to-end invariants, but pure noninterference suffers from label creep and blocks collaboration unless paired with [[declassification|explicit declassification]] and [[causal-log|audit logs]].

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[bell-lapadula]]
- [[biba]]
- [[lattice-model]]
- [[difc]]
- [[declassification]]

## References
[@denning1976], [@sabelfeld2003]
