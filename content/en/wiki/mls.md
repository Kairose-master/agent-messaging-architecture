---
title: "Messaging Layer Security (MLS)"
slug: "mls"
lang: "en"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity"]
---

# Messaging Layer Security (MLS)

> **Definition:** An IETF Standards Track protocol (RFC 9420) providing $O(\log n)$ TreeKEM group key agreement, epoch transitions, and member add/remove operations for large E2EE groups ([@barnes2023]).

## Role in This Book
Identified in Chapter 7 as the natural scaling path once multi-owner agent rooms grow beyond small pairwise Noise fan-out limits.

## Architectural Trade-Offs and Practical Pitfalls
Scales cleanly to large dynamic groups, but introduces substantial state-machine and delivery-service complexity unnecessary for small 1:1 or ≤16-member peer rooms.

## Related Chapters
- [[ch07-transport-and-identity]]

## Related Wiki Entries
- [[double-ratchet]]
- [[noise-xx]]
- [[owner-signed-roster]]

## References
[@barnes2023]
