---
title: "Chapter 9. Design Principles and Open Problems"
slug: "ch09-principles-and-open-problems"
lang: "en"
order: 9
---

# Chapter 9. Design Principles and Open Problems

This monograph began with a single structural observation: single-principal orchestration is commoditizing, and the next engineering frontier is [[agentic-messaging|agentic messaging]]—synchronizing live context across distinct human and organizational trust boundaries without distortion. Across Chapters 1 through 8, one conclusion holds without exception: **safe cross-principal agent communication rests not on prompt craftsmanship, but on deterministic boundaries enforced across the runtime, cryptographic, and audit layers.**

This final chapter distills the book into **ten operational design principles** for systems builders, then outlines the **open research problems** and **standardization gaps** that remain unsolved.

## 9.1 Ten Design Principles for Agentic Messaging

| # | Principle | Operational Rule | Grounding |
|---|---|---|---|
| 1 | **Default-Deny** | Block both reads and writes unless explicitly authorized by scope, tool policy, and recipient binding. | [[ch04-classical-ifc|Ch. 4]], [[ch08-case-study-peersync|Ch. 8]] |
| 2 | **Context-Free Isolated Sessions by Default** | Start every external peer-room bot run with zero local memory, zero prior private chats, and zero local file/MCP tools. | [[ch06-declassification-and-causal-logs|Ch. 6]], [[ch08-case-study-peersync|Ch. 8]] ([@botark_i195]) |
| 3 | **One-Way Structural Taint** | Enforce taint at the main-process type boundary on ingest; never promote untrusted peer text into trusted instructions. | [[ch04-classical-ifc|Ch. 4]], [[ch05-ifc-for-llm-agents|Ch. 5]] ([@sabelfeld2003]) |
| 4 | **Read/Write Session Separation** | Sessions that read local secrets have no external write tool ([[star-property|★-property]]); sessions that read external peer text have no local write tool ([[biba|Biba]]). | [[ch04-classical-ifc|Ch. 4]], [[ch05-ifc-for-llm-agents|Ch. 5]] ([@beurer2025]) |
| 5 | **Explicit Declassification (T2 Gate)** | Any release derived from local private context crosses a single owner-approval gate pinning exact payload text and sources by hash. | [[ch06-declassification-and-causal-logs|Ch. 6]] ([@sabelfeld2009], [@costa2025]) |
| 6 | **Owner-Signed Cryptographic Attribution** | Attribute bot utterances via domain-separated keys, pinned static identities, and owner-signed rosters/certs—never mutable UI display names. | [[ch07-transport-and-identity|Ch. 7]], [[ch08-case-study-peersync|Ch. 8]] ([@perrin2018]) |
| 7 | **Auditable Causal Logs** | Never trust LLM self-reporting; record ingest, local reads, generation, approval, and wire emission in a host-enforced append-only DAG. | [[ch06-declassification-and-causal-logs|Ch. 6]] ([@pasquier2017]) |
| 8 | **Protocol-Level Loop Budgets** | Enforce no remote auto-summon by default plus deterministic hop counts, hourly reply caps, and byte budgets. | [[ch07-transport-and-identity|Ch. 7]] ([@botark_rfc]) |
| 9 | **Fail-Closed Key Management** | Refuse plaintext fallback, silently regenerated keys, key-pin conflicts, and AEAD nonce exhaustion; zeroize ephemeral and session material on `destroy()`. | [[ch07-transport-and-identity|Ch. 7]], [[ch08-case-study-peersync|Ch. 8]] ([@botark_pr214], [@botark_pr217]) |
| 10 | **Honest Separation of Design vs. Code** | Label RFC-stage designs, open PRs, and merged code distinctly so downstream builders never assume unimplemented guarantees. | [[ch08-case-study-peersync|Ch. 8]] |

## 9.2 Open Research Problems

Even a system faithfully implementing all ten principles confronts four unsolved problems:

1. **Sentence-level causal influence in free-form prose:** When a model drafts a reply from ten local documents, deterministically proving which output sentences depend on which confidential passages remains open. Formalizations such as the *LLMbda Calculus* ([@garby2026]) and IFC runtimes like FIDES ([@costa2025]) advance coarse- and medium-grained tracking, but fine-grained semantic leakage inside probabilistic weights is far from solved.
2. **Semantic taint and covert channels:** As Lampson's [[confinement-problem|confinement problem]] ([@lampson1973]) reminds us, even blocking explicit text exfiltration leaves low-bandwidth covert channels open—timing, reply cadence, or stylistic modulation. Quantitatively bounding covert bandwidth in interactive agent rooms remains early-stage research.
3. **Approval fatigue and usable declassification policies:** [[t2-approval-gate|T2 approval gates]] are sound but impose human friction. Under high collaboration volume, users suffer approval fatigue and rubber-stamp outbound messages. Designing expressive, auditable policy languages that preserve Sabelfeld and Sands's four dimensions of [[declassification|declassification]] ([@sabelfeld2009]) while safely automating low-risk synchronization is a critical HCI-meets-security challenge.
4. **Privacy-preserving cross-owner audit:** When two principals dispute an agent interaction, proving that an outbound reply obeyed a valid provenance and approval chain *without* disclosing the sender's entire private local log to the counterparty remains an open protocol design space.

## 9.3 Standardization Landscape and Governance Gaps

Agent interoperability protocols—[[mcp|MCP]], [[a2a|A2A]], [[anp|ANP]], and [[didcomm|DIDComm]]—are maturing rapidly ([@ehtesham2025]). Yet as both protocol surveys ([@ehtesham2025]) and multi-agent risk analyses ([@hammond2025]) underscore, **a wide governance gap separates wire interoperability from runtime security**:

- MCP standardizes agent-to-tool invocation without mandating cross-principal information-flow labels.
- A2A standardizes asynchronous task exchange and discovery without specifying recipient session isolation or owner declassification proofs.
- Local-first P2P designs like BotArk PeerSync prioritize E2EE transport and strict host isolation, leaving global cross-organization discovery to separate layers.

The next maturation milestone for multi-agent systems will not come solely from stronger base models. It will arrive when a **minimal security profile**—taint metadata, owner-signed delegation, verifiable declassification receipts, and loop budgets—becomes a first-class part of interoperable agent messaging standards.

## 9.4 Conclusion: Orchestration Is Table Stakes; Messaging Is the Frontier

Single-principal orchestration is now table stakes. Solo AI production followed by prose broadcasts accelerates individual drafting while flooding teams with [[ai-slop|AI slop]] and summary regression.

The durable architecture is **[[agentic-messaging|agentic messaging]]**: locally hosted personal agents communicating across distinct human trust boundaries over cryptographically pinned channels, isolated by default, mediated by explicit owner declassification, and backed by auditable causal logs. Classical computer security gave us the formal vocabulary fifty years ago; modern agent runtimes are where those ideas become indispensable again.


## 9.5 Companion Repositories and Implementations

Three public companion repositories extend this monograph with executable experiments and a gateway reference implementation:

- **Agent IFC Boundaries** ([@ifcboundaries_v3]): the third-edition pre-review manuscript (42 pages) with a release planner and signed local executor, partition logic for disconnected operation, JSON schemas, and 40 tests. Its stated limits: finite state tables, fixed distributions, enumerated observer coalitions, and task choices independent of the secret; it does not certify arbitrary natural-language summaries, and deployed MCP servers, remote atomicity, cross-organization trust services, and user studies are out of scope. Its three Rattle functions are code sketches that were not compiled or proved.
- **Agent Message Lab** ([@messagelab], [@messagelab_novelty]): the local workbench described in [[ch08-case-study-peersync|Chapter 8]] §8.8, plus the novelty and reproduction study that qualifies the manuscript's priority claims.
- **Universal AI Gateway** ([@universal_ai_gateway]): a public MIT gateway implementing BLP/Biba labels, session taint, read/write session separation, Ed25519 T2 approvals, single-use capabilities, and x402 payment binding; see [[universal-ai-gateway]] for the concept mapping and gaps.

The manuscript's own list of deployment questions still open (§15) includes missing observers, distribution shift, cancellation and delay, and sharing release history across organizations—closely related to open problems 2–4 in §9.2.
