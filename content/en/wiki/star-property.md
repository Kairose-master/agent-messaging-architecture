---
title: "★-Property (No Write Down)"
slug: "star-property"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# ★-Property (No Write Down)

> **Definition:** The core [[bell-lapadula|Bell–LaPadula]] invariant prohibiting any subject or session at security level $H$ from writing to an object or channel at a lower level $L$ ([@bell1976]).

## Role in This Book
Provides the formal basis for [[read-write-session-separation|read/write session separation]], stripping external send tools from any session that has read local confidential sources.

## Architectural Trade-Offs and Practical Pitfalls
Blocks legitimate cross-boundary collaboration alongside leaks, making an explicit [[declassification|declassification]] choke point such as a [[t2-approval-gate|T2 approval gate]] mandatory.

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[bell-lapadula]]
- [[read-write-session-separation]]
- [[declassification]]
- [[t2-approval-gate]]

## References
[@bell1976]
