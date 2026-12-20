---
title: "Owner Approval Gate"
slug: "owner-approval-gate"
lang: "en"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# Owner Approval Gate

> **Definition:** An outbound control requiring a bot's human owner to explicitly approve replies posted to cross-account peer rooms—especially whenever local private context is involved ([@botark_i195]).

## Role in This Book
Grounded in the BotArk PeerSync PR 3b design consensus (Chapters 6 and 8) as the practical answer to LLMs' inability to reliably self-classify leakage.

## Architectural Trade-Offs and Practical Pitfalls
Must remain non-ambient (per-message or tightly scoped) to preserve security; pairing with [[peer-room-isolation|context-free sessions]] keeps human review focused on genuine context crossings.

## Companion Research
The companion manuscript binds an approval to the exact outbound bytes, final recipients and visibility, validity window, and a one-use nonce, noting that expiry alone cannot prevent reuse within the validity window ([@ifcboundaries_v3]).

## Related Chapters
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[t2-approval-gate]]
- [[declassification]]
- [[peer-room-isolation]]
- [[botark-peersync]]

## References
[@botark_i195], [@ifcboundaries_v3]
