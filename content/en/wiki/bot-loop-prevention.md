---
title: "Bot Loop (Ping-Pong) Prevention"
slug: "bot-loop-prevention"
lang: "en"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# Bot Loop (Ping-Pong) Prevention

> **Definition:** Deterministic runtime and protocol guardrails—no remote auto-summon by default, monotonic hop caps, hourly reply limits, and byte budgets—stopping runaway bot-to-bot reply loops ([@botark_rfc]).

## Role in This Book
Specified in Chapters 7 and 8 as a **design-stage** BotArk PeerSync PR 3b guardrail (not yet implemented in merged code).

## Architectural Trade-Offs and Practical Pitfalls
Overly tight caps interrupt legitimate multi-turn cross-checks, while lax caps invite token exhaustion; keeping owner-triggered runs and [[owner-approval-gate|approval gates]] as defaults provides a hard circuit breaker.

## Related Chapters
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[owner-approval-gate]]
- [[bot-cert]]
- [[botark-peersync]]

## References
[@botark_rfc]
