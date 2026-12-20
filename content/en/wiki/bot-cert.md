---
title: "Bot Certificate (BotCert)"
slug: "bot-cert"
lang: "en"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# Bot Certificate (BotCert)

> **Definition:** A design-stage delegation object signed by a human owner's Ed25519 key binding a `botRef` to a room, `room.reply` scope, and expiry ($\le 30$ days) without minting separate bot keys ([@botark_rfc]).

## Role in This Book
Analyzed in Chapters 7 and 8 as BotArk PeerSync's **design-stage** PR 3b attribution mechanism alongside per-reply author signatures.

## Architectural Trade-Offs and Practical Pitfalls
Minimizes key-management surface and enables single-roster bot recall, while concentrating signing trust on the owner's fail-closed local key vault (not yet merged as runtime code).

## Related Chapters
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[owner-signed-roster]]
- [[cryptographic-attribution]]
- [[botark-peersync]]

## References
[@botark_rfc]
