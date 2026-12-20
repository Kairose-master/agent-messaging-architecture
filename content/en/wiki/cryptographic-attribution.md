---
title: "Cryptographic Attribution"
slug: "cryptographic-attribution"
lang: "en"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity"]
---

# Cryptographic Attribution

> **Definition:** Binding every peer message and bot utterance to an accountable human principal via pinned static keys, deterministic `peerId` digests, domain-separated keys, and author signatures ([@perrin2018], [@botark_pr217]).

## Role in This Book
Answers Chapter 1's foundational 'who spoke under whose authority' question at the protocol layer in Chapter 7.

## Architectural Trade-Offs and Practical Pitfalls
Transport authentication (Noise) only authenticates the immediate hop; forwarded group rooms require end-to-end author signatures, and key loss must fail closed via revocation and re-pairing.

## Related Chapters
- [[ch07-transport-and-identity]]

## Related Wiki Entries
- [[noise-xx]]
- [[owner-signed-roster]]
- [[bot-cert]]
- [[botark-peersync]]

## References
[@perrin2018], [@botark_pr217], [@botark_rfc]
