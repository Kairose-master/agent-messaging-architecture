---
title: "Noise XX Handshake"
slug: "noise-xx"
lang: "en"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# Noise XX Handshake

> **Definition:** A three-message Noise Protocol Framework pattern (`-> e`, `<- e, ee, s, es`, `-> s, se`) establishing mutual authentication and forward-secret transport keys without prior static-key knowledge ([@perrin2018]).

## Role in This Book
Anchors Chapters 7 and 8 as the CA-free transport handshake implemented and hardened in BotArk's shared crypto module ([@botark_pr212], [@botark_pr214]).

## Architectural Trade-Offs and Practical Pitfalls
Avoids centralized PKI, but requires out-of-band fingerprint/SAS verification and immutable static-key pinning on reconnect; when the responder key is known via QR invite, `Noise_IKpsk2` ([@botark_rfc]) reduces latency to 1-RTT.

## Related Chapters
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[cryptographic-attribution]]
- [[double-ratchet]]
- [[botark-peersync]]

## References
[@perrin2018], [@botark_pr212], [@botark_pr214], [@botark_rfc]
