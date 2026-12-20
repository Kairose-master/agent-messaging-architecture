---
title: "Preface"
slug: "preface"
lang: "en"
order: 0
---

# Preface

This monograph grew out of a short essay written on December 19, 2026: *The Era of Agent Orchestration Is Over — Welcome to Agentic Messaging*. Its core claim was direct. [[single-principal-orchestration|Single-principal orchestration]]—one user directing a tree of sub-agents inside a shared trust boundary—is rapidly commoditizing. The next bottleneck is [[agentic-messaging|agentic messaging]]: a communication layer that lets agents belonging to different owners and organizations synchronize live context without distortion. Supporting that layer is not a prompting problem; it is a systems security problem rooted in classical [[information-flow-control|information flow control (IFC)]]—[[bell-lapadula|Bell–LaPadula (BLP)]], [[biba|Biba]]—and [[cryptographic-attribution|cryptographic attribution]].

A short essay sharpens a thesis, but it necessarily omits the counterexamples and engineering constraints that appear the moment you build a real system. The seed essay argued for bringing BLP's [[star-property|★-property (No Write Down)]] into agent runtimes. Yet for a large language model producing free-form natural language, tracking sentence-level causal influence from specific confidential input tokens is unsolved. In the public design discussion for [[botark-peersync|BotArk PeerSync]] ([@botark_i195]), the repository maintainer explicitly cautioned against attempting to enforce BLP labels on free-form LLM text, recommending instead a pragmatic baseline: default-deny, isolated context-free sessions, and explicit outbound [[owner-approval-gate|owner approval gates]]. Rather than repeating the original thesis uncritically, this book cross-examines classical security theory, recent LLM agent security literature, messaging and agent protocol specifications, and real open-source design threads to establish where formal guarantees hold and where pragmatic compromises begin.

## Intended Audience

This book is written for two groups:

1. **Systems and security engineers** designing cross-account or cross-organization agent messaging transports, gateways, and runtime isolation boundaries.
2. **Multi-agent and security researchers** working at the intersection of [[indirect-prompt-injection|indirect prompt injection]], [[difc|decentralized information flow control (DIFC)]], [[declassification|declassification]], execution [[provenance|provenance]], and agent interoperability protocols ([[mcp|MCP]], [[a2a|A2A]], [[anp|ANP]]).

## Verification Policy and Conventions

The most common failure mode of AI-assisted technical writing is fabricated citations, wrong dates, and invented benchmark numbers. This monograph enforces three strict rules:

- **Verified primary sources only:** Every citation key resolves to a primary paper, specification, RFC, or public GitHub artifact whose title, authors, year, and identifier were directly verified via arXiv, Crossref, OpenAlex, official specification pages, or the GitHub REST API. Unverified metrics are omitted.
- **Strict separation of implemented vs. designed:** In [[ch08-case-study-peersync|Chapter 8]] (BotArk PeerSync), code merged to `main` ([@botark_pr212], [@botark_pr214]), open pull requests under review ([@botark_pr217]), and RFC-only design items ([@botark_rfc], [@botark_i195]) are explicitly distinguished.
- **Conceptual treatment of private patterns:** No secrets, internal paths, or source code from private repositories are cited or reproduced. Gateway patterns such as the [[t2-approval-gate|T2 approval gate]], [[read-write-session-separation|read/write session separation]], and [[causal-log|auditable causal logs]] are analyzed strictly as reproducible architectural primitives.

## Structure and How to Read

The book is published as a bilingual wiki-style web monograph with 1:1 URL parity between English (`/en/`) and Korean (`/ko/`) across all chapters, concept entries, diagrams, and references.

- **Chapters 1–3 (Problem Diagnosis):** The limits of single-principal orchestration ([[ch01-after-orchestration|Ch. 1]]), collaboration bottlenecks, [[ai-slop|AI slop]], and distortion cascades ([[ch02-bottlenecks-and-slop|Ch. 2]]), and why the [[inbox-model|email/inbox model]] fails as an agent communication substrate ([[ch03-limits-of-inbox-model|Ch. 3]]).
- **Chapters 4–6 (Information Flow and Audit):** Classical IFC and OS-level DIFC ([[ch04-classical-ifc|Ch. 4]]), prompt injection, isolation, and session separation for LLM agents ([[ch05-ifc-for-llm-agents|Ch. 5]]), and explicit declassification paired with auditable causal logs ([[ch06-declassification-and-causal-logs|Ch. 6]]).
- **Chapters 7–9 (Protocols, Case Study, Principles):** Cryptographic attribution, transport protocols, and loop prevention ([[ch07-transport-and-identity|Ch. 7]]), the BotArk PeerSync case study and general gateway patterns ([[ch08-case-study-peersync|Ch. 8]]), and ten design principles plus open research problems ([[ch09-principles-and-open-problems|Ch. 9]]).

You can read sequentially from Chapter 1 to Chapter 9, or jump through the linked wiki entries as reference cards for specific formal properties and protocol trade-offs.
