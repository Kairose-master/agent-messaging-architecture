---
title: "Provenance"
slug: "provenance"
lang: "en"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs"]
---

# Provenance

> **Definition:** The systematic recording of lineage—which inputs, transformations, principals, and approvals produced an artifact or action—typically structured as a DAG ([@pasquier2017], [@sequeira2026]).

## Role in This Book
Connects Chapter 2's defense against summary regression with Chapter 6's execution auditing and counterfactual replay ([@shah2026]).

## Architectural Trade-Offs and Practical Pitfalls
Whole-system capture (CamFlow) offers strong completeness at higher storage overhead; agent gateways trade granularity by hashing context-window slices and wire frames.

## Companion Research
Companion research stresses that a signed self-report proves only who made the statement, and asks which execution records must be grouped as one observation—since separately safe sender and body observations can jointly reveal a secret ([@ifcboundaries_v3], [@messagelab_novelty]).

## Related Chapters
- [[ch06-declassification-and-causal-logs]]

## Related Wiki Entries
- [[causal-log]]
- [[model-collapse]]
- [[t2-approval-gate]]

## References
[@pasquier2017], [@sequeira2026], [@shah2026], [@ifcboundaries_v3], [@messagelab_novelty]
