---
title: "Owner-Signed Roster"
slug: "owner-signed-roster"
lang: "en"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# Owner-Signed Roster

> **Definition:** A design-stage group membership directory (`RoomRoster`) signed by the room admin's Ed25519 key and hash-chained via `epoch` and `prevHash` ([@botark_rfc]).

## Role in This Book
Examined in Chapters 7 and 8 as a **design-stage** BotArk PeerSync PR 3a primitive defending against membership tampering and equivocation.

## Architectural Trade-Offs and Practical Pitfalls
Avoids centralized group servers, but relies on admin-key integrity—requiring strict equivocation detection (keep first roster, flag conflict, never merge); not yet implemented in merged code.

## Related Chapters
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[bot-cert]]
- [[cryptographic-attribution]]
- [[mls]]
- [[botark-peersync]]

## References
[@botark_rfc]
