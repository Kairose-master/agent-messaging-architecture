---
title: "Read/Write Session Separation"
slug: "read-write-session-separation"
lang: "en"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents","ch08-case-study-peersync"]
---

# Read/Write Session Separation

> **Definition:** A runtime isolation pattern removing external send tools from sessions that read local secrets ([[star-property|★-property]]) and removing local write tools from sessions that ingest untrusted external input ([[biba|Biba]]) ([@willison2023], [@beurer2025]).

## Role in This Book
Serves in Chapters 5 and 8 as the primary deterministic defense achievable today despite the infeasibility of sentence-level LLM information-flow tracking. For a concrete `read`/`write` session taint split in `LiveGateway`, see [[universal-ai-gateway]].

## Architectural Trade-Offs and Practical Pitfalls
Simple to enforce and audit at session boundaries, but requires an explicit handoff through a [[t2-approval-gate|T2 approval gate]] whenever private local context must inform an external reply.

## Related Chapters
- [[ch05-ifc-for-llm-agents]]
- [[ch08-case-study-peersync]]

## Related Wiki Entries
- [[star-property]]
- [[biba]]
- [[t2-approval-gate]]
- [[peer-room-isolation]]
- [[universal-ai-gateway]]

## References
[@willison2023], [@beurer2025]
