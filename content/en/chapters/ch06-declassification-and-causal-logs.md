---
title: "Chapter 6. Declassification and Auditable Causal Logs"
slug: "ch06-declassification-and-causal-logs"
lang: "en"
order: 6
diagrams: ["D4"]
---

# Chapter 6. Declassification and Auditable Causal Logs

Strict noninterference—preventing even a single bit of high-confidentiality information from influencing low-confidentiality outputs—is mathematically clean and practically useless for collaboration. The entire point of cross-owner agentic messaging is **controlled information release**: letting my agent confirm an interface constraint from my local spec to your team's agent without dumping my private workspace.

A workable architecture therefore rests on two complementary pillars: **explicit [[declassification|declassification]]** for ex-ante control at the outbound boundary, and **[[causal-log|auditable causal logs]]** paired with **[[peer-room-isolation|isolated peer-room contexts]]** to compensate for the impossibility of deterministic sentence-level tracking inside an LLM.

## 6.1 Four Dimensions of Declassification: What, Who, Where, When

Sabelfeld and Sands ([@sabelfeld2009]) systematized declassification policies along four orthogonal dimensions. Each dimension translates directly into an engineering requirement for agentic messaging:

| Dimension | Question | Realization in Agentic Messaging |
|---|---|---|
| **What** | Which derived subset of information is released? | A bounded summary, specific interface fact, or redacted excerpt—not raw local files |
| **Who** | Who holds authority to relax confidentiality? | Strictly the **data owner** (per [[decentralized-label-model|DLM]], [@myers2000])—never the bot or a remote peer |
| **Where** | At which choke point does the security level drop? | A single deterministic [[t2-approval-gate|approval gate]] between local read and external send |
| **When** | Under what condition or time bound is release valid? | Only after explicit owner confirmation, scoped to a single outbound message or bounded lease |

Omitting any of the four dimensions turns declassification into a bypass. The **Who** dimension is non-negotiable: if a prompt-injected agent is allowed to self-approve that its own reply "contains no secrets," the declassification boundary does not exist.

## 6.2 Modeling the T2 Owner Approval Gate as Declassification

In general AI gateways and cross-account messaging designs, requiring explicit human confirmation before an irreversible outbound send or confidentiality downgrade is modeled as a **[[t2-approval-gate|T2 approval gate]]** (or **[[owner-approval-gate|owner approval gate]]**).

From an IFC standpoint, this gate is not a cosmetic confirmation dialog; it is the **trusted declassifier**. To remain sound, it must satisfy four invariants:

1. **Payload immutability (WYSIWYS):** The exact outbound text and attached metadata shown to the owner are hashed and frozen; the LLM cannot rewrite the message after approval.
2. **Source visibility:** Every local file, memory slice, or prior thread consulted to draft the reply is surfaced alongside the draft ([@botark_i195]). An owner cannot meaningfully declassify what they cannot inspect.
3. **Non-ambient authority:** Approving one reply does not silently grant standing auto-send privileges for future messages in that room.
4. **Non-bypassability:** Local read sessions expose no direct socket-send tool that circumvents the gate.

## 6.3 Whole-System Provenance: Lessons from CamFlow

While declassification enforces ex-ante boundaries, **[[provenance|provenance]]** provides ex-post accountability and causal reconstruction. In operating systems security, Pasquier et al. ([@pasquier2017]) built **CamFlow**, capturing whole-system provenance at the Linux Security Modules (LSM) layer as a directed acyclic graph (DAG) of reads, writes, and process executions.

CamFlow's decisive lesson for agent systems is simple: **never rely on application-emitted self-reporting logs.** If an LLM agent is prompt-injected or hallucinating, its own prose logs can omit or misstate what it accessed. Provenance edges must be captured deterministically by the host runtime outside the model.

## 6.4 Execution Provenance and Causal Replay for LLM Agents

Recent security research brings provenance directly into LLM agent runtimes:

- **Agent-Sentry ([@sequeira2026]):** Sequeira et al. track execution provenance across agent turns to bound how untrusted inputs can influence privileged actions.
- **Causal Agent Replay ([@shah2026]):** Shah introduces counterfactual replay over agent execution traces to attribute failures back to the specific inputs or tool results that causally produced them.

Together, these works highlight a practical division of labor. Even though we cannot yet prove sentence-level causal attribution inside transformer weights ([[ch05-ifc-for-llm-agents|Chapter 5]]), **the host runtime can deterministically record and replay the exact set of inputs placed into every context window, every tool invocation, every approval hash, and every wire frame emitted.**

## 6.5 A Minimal Record Model for Auditable Causal Logs

A practical **[[causal-log|auditable causal log]]** in an agent messaging gateway requires five deterministic event types linked by `parent_ids`:

| Event Type | Required Fields | Security & Audit Role |
|---|---|---|
| `INGEST` | `event_id`, `room_id`, `sender_peer_id`, `taint_label`, `content_hash` | Pins inbound untrusted data and its taint class |
| `CONTEXT_READ` | `event_id`, `session_id`, `source_uri`, `conf_label`, `slice_hash` | Pins exact local sources injected into the context window |
| `MODEL_GEN` | `event_id`, `session_id`, `parent_ids[]`, `model_id`, `output_hash` | Binds model output to its exact input provenance set |
| `DECLASSIFY` | `event_id`, `parent_ids[]`, `approver_id`, `approved_hash`, `timestamp` | Proves owner approval over the immutable output hash |
| `EMIT` | `event_id`, `parent_ids[]`, `target_room_id`, `frame_sig`, `wire_hash` | Links the signed wire frame back to prior governance |

Stored as an append-only hash chain, this log lets an auditor or incident responder walk backward from any `EMIT` event to establish: (1) which local sources entered the context window, (2) whether untrusted peer inputs shared that window, and (3) which principal signed off on the exact released bytes.

## 6.6 Isolated Peer-Room Contexts: Context-Free Sessions by Default

Approval gates suffer from a real operational hazard: **approval fatigue**. If every trivial peer-room message triggers a modal approval, users will either disable the gate or click blindly.

The [[botark-peersync|BotArk PeerSync]] design discussion ([@botark_i195], [@botark_rfc]) resolves this cleanly by making **context-free isolated sessions the default**. When a bot runs inside a peer room:

1. No local long-term memory is mounted.
2. No prior private chats are injected.
3. No local filesystem or privileged MCP tools are attached.
4. Internal workspace control markers (`[TOOL]`, `[HANDOFF]`, `[FINAL]`) are disabled and line-leading markers in inbound peer text are escaped.

When a session has read zero local confidential sources ($L_{\text{read}} = \bot$), it cannot leak local secrets even if compromised by an inbound prompt injection. Only when an owner explicitly opts in to attach local context—or when a local read session hands off a draft—does the declassification gate fire. This splits traffic into a **low-friction safe default** and an **explicitly audited escalation path**.

{{diagram:D4}}

## 6.7 Combining Ex-Ante Enforcement with Ex-Post Audit

Resilient information-flow security in agentic messaging combines three layers:

- **Prevention (ex-ante):** [[peer-room-isolation|context-free peer-room isolation]], [[read-write-session-separation|read/write session separation]], and [[fides|IFC/taint boundaries]] ([@costa2025]).
- **Mediation (boundary):** [[t2-approval-gate|T2 owner declassification gates]] ([@sabelfeld2009]).
- **Accountability (ex-post):** [[causal-log|auditable causal logs]] and counterfactual replay ([@pasquier2017], [@sequeira2026], [@shah2026]).

All three layers presuppose one remaining foundation: knowing *cryptographically* which peer sent a frame, which owner authorized a bot, and how to guarantee that autonomous peers do not trap each other in infinite reply loops. [[ch07-transport-and-identity|Chapter 7]] turns to transport, identity, protocols, and termination.
