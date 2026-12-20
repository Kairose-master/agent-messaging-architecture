---
title: "FIPA ACL and KQML"
slug: "fipa-acl-kqml"
lang: "en"
category: "Protocols & Standards"
chapters: ["ch03-limits-of-inbox-model","ch07-transport-and-identity"]
---

# FIPA ACL and KQML

> **Definition:** Classic speech-act-based agent communication languages standardizing performatives (`inform`, `request`, `ask-one`) and communicative semantics ([@finin1994], [@fipa2002], [@labrou1999]).

## Role in This Book
Cited in Chapters 3 and 7 as the historical lesson that structuring message semantics alone does not establish trust boundaries or information-flow security.

## Architectural Trade-Offs and Practical Pitfalls
Cleanly formalized intent, but lacked cryptographic owner delegation, taint isolation, and declassification primitives required by modern multi-principal LLM agents.

## Related Chapters
- [[ch03-limits-of-inbox-model]]
- [[ch07-transport-and-identity]]

## Related Wiki Entries
- [[inbox-model]]
- [[a2a]]
- [[cryptographic-attribution]]

## References
[@fipa2002], [@finin1994], [@labrou1999]
