---
title: "Double Ratchet"
slug: "double-ratchet"
lang: "en"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity"]
---

# Double Ratchet

> **Definition:** An E2EE messaging algorithm combining symmetric KDF ratchets with Diffie–Hellman ratchets to deliver forward secrecy and post-compromise security over asynchronous 1:1 threads ([@perrin2025]).

## Role in This Book
Situates agent transport design in Chapter 7 within the lineage of human E2EE messengers and contrasts per-message ratcheting with periodic Noise re-handshakes.

## Architectural Trade-Offs and Practical Pitfalls
Strong per-message recovery from state compromise, at the expense of heavier asynchronous state management; large group rooms generally favor [[mls|MLS]].

## Related Chapters
- [[ch07-transport-and-identity]]

## Related Wiki Entries
- [[noise-xx]]
- [[mls]]
- [[didcomm]]

## References
[@perrin2025]
