---
title: "DIDComm"
slug: "didcomm"
lang: "en"
category: "Protocols & Standards"
chapters: ["ch07-transport-and-identity"]
---

# DIDComm

> **Definition:** A DIF-ratified specification (v2.1) defining transport-agnostic, DID-authenticated encrypted message envelopes and mediator routing without a central identity provider ([@didcomm]).

## Role in This Book
Evaluated in Chapter 7 as a decentralized identity and envelope layer for cross-organization agent federation.

## Architectural Trade-Offs and Practical Pitfalls
Decouples messaging from transport and central IdPs, but adds DID resolution overhead and leaves LLM runtime IFC and [[owner-approval-gate|owner approval]] to upper layers.

## Related Chapters
- [[ch07-transport-and-identity]]

## Related Wiki Entries
- [[anp]]
- [[cryptographic-attribution]]
- [[a2a]]

## References
[@didcomm]
