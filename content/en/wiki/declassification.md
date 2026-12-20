---
title: "Declassification"
slug: "declassification"
lang: "en"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs"]
---

# Declassification

> **Definition:** The controlled release of information derived from high-confidentiality sources into lower-confidentiality channels governed along What, Who, Where, and When dimensions ([@sabelfeld2009]).

## Role in This Book
Formally anchors Chapter 6's design of [[t2-approval-gate|T2]] and [[owner-approval-gate|owner approval gates]] as trusted declassifiers.

## Architectural Trade-Offs and Practical Pitfalls
Without declassification, strict IFC halts collaboration; with lax authority rules (especially letting a bot self-declassify), IFC collapses completely.

## Companion Research
The companion third-edition manuscript treats summarization as a transformation rather than declassification: a generated output's label joins all visible dependency labels, and lowering a label remains an authorized act ([@ifcboundaries_v3]).

## Related Chapters
- [[ch06-declassification-and-causal-logs]]

## Related Wiki Entries
- [[t2-approval-gate]]
- [[owner-approval-gate]]
- [[star-property]]
- [[decentralized-label-model]]

## References
[@sabelfeld2009], [@myers2000], [@ifcboundaries_v3]
