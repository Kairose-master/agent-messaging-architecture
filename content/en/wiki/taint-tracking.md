---
title: "Taint Tracking"
slug: "taint-tracking"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc","ch05-ifc-for-llm-agents","ch08-case-study-peersync"]
---

# Taint Tracking

> **Definition:** A dynamic information-flow technique tagging untrusted external inputs as tainted and propagating those tags at runtime to block entry into privileged sinks ([@sabelfeld2003]).

## Role in This Book
Used in Chapters 4, 5, and 8 as the first-line runtime boundary separating remote peer text from trusted local instructions—enforced via branded host types rather than advisory JSON flags in BotArk PeerSync ([@botark_i195], [@botark_rfc]).

## Architectural Trade-Offs and Practical Pitfalls
Practical to retrofit onto host runtimes, but blind to implicit control flows and opaque LLM attention mixing; must be paired with [[read-write-session-separation|session separation]].

## Related Chapters
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[information-flow-control]]
- [[indirect-prompt-injection]]
- [[peer-room-isolation]]

## References
[@sabelfeld2003], [@botark_i195], [@botark_rfc]
