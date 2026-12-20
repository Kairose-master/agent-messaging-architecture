---
title: "Peer-Room Isolation"
slug: "peer-room-isolation"
lang: "en"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# Peer-Room Isolation

> **Definition:** A default-deny runtime posture executing peer-room bots in fresh, context-free sessions stripped of local memory, private chat history, local files, MCP tools, and workspace control markers ([@botark_i195], [@botark_rfc]).

## Role in This Book
Forms the safe operational baseline in Chapters 6 and 8 for multi-owner collaboration rooms.

## Architectural Trade-Offs and Practical Pitfalls
Eliminates accidental local secret leakage and reduces approval fatigue by default, requiring explicit opt-in context attachment or [[owner-approval-gate|owner approval]] when private local grounding is needed.

## Related Chapters
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[read-write-session-separation]]
- [[taint-tracking]]
- [[owner-approval-gate]]
- [[botark-peersync]]

## References
[@botark_i195], [@botark_rfc]
