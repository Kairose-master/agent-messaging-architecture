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


## 6.8 Companion Research: Joint Observation and Four Enforcement Boundaries

The companion pre-review manuscript *Enforcing Information Flow in Multi-Principal LLM Agents: Release Planning under Joint Observation* (third edition, 2026-12-20; [@ifcboundaries_v3]) revisits this chapter's boundaries and asks a further question: **what can several individually permitted answers reveal once the same observer pools them?** Its opening example is simple. If an eastern and a western depot each disclose only their own shipment time slot, and the slots are independent and equally likely, neither answer alone reveals whether the two shipments overlap—yet a dispatch system that stores both answers can settle that fact. Both signatures can be valid and the inference still stands.

### Binding Approvals to One Release (§3)

The manuscript defines *label laundering* as removing a constraint from all later uses on the strength of a single approval or transformation, and maps Sabelfeld and Sands's four dimensions onto what the approver must see and what the executor must prove. Its approval record binds the exact outbound bytes (after fixed normalization), the final recipients and visibility, a trusted-clock validity window, and a nonce of at least 128 bits that is consumed together with the execution intent and audit evidence in one transaction. It notes that expiry alone cannot stop reuse inside the validity window, and that one approval procedure issuing two different nonces can still cause a double send unless the business identifier and allowed slot are also unique. This directly supports the destination and expiry binding raised in community review of this chapter.

### Summaries Are Transformations, Not Declassification (§4)

The manuscript proposes that a `MODEL_GEN` output label is at least the join of the program-counter, session, and all visible dependency labels (prompt, retrieval, tool results, memory, and cache state), and that a model's own claim to have read only part of its input is no reason to shrink that set. It also notes that a constant message body can leak one bit through whether or when it is sent, so checking body bytes alone misses the leak.

### Who Attests Provenance (§5)

It distinguishes observation from self-reporting: a signed self-report proves only who made the statement. It also warns that audit records can themselves leak—replicating full model inputs and outputs into an operator trace breaks the original reader policy, and even a bare content hash can reveal a secret when only two candidate states exist. Its proposed record keeps a keyed tag and a random evidence reference in the hash chain, with the encoded evidence sealed separately.

### MCP and the Confused Deputy (§6)

The manuscript separates the principal that chooses a tool name from the principal whose authority the tool exercises, and distinguishes what MCP specifies from what deployers must decide, proposing per-call delegated authority checked by the final executor.

### Joint-Observation Release Planning (§§9–14)

The proposed planner fixes the answers a task truly needs, checks each observer coalition's pooled history and candidate releases *before* reading the private state, reserves release functions (not realized values) in a shared ledger, and re-checks reservation, signed body, recipient, and roster generation when the effect is committed. If the required answers alone already exceed the bound, no representation that preserves them removes the violation (Proposition 2).

Reported finite-model results (synthetic; not estimates of real-world incident rates):

| Check | Result |
|---|---|
| 114,688 label states for two owners (§8) | Omitting control dependencies wrongly allows 14,735; requiring only one owner's approval wrongly allows 43,362 |
| Triples from 70 individually safe binary functions on 8 states (§12) | Of 54,740 triples, 9,928 pass every pairwise check, and 192 of those fail jointly; 192 = 2 × (4!)² / 3! |
| 164,220 placements of three functions on two sites (§13) | Cross-boundary minimal-conflict criterion disagreed with direct checking in 0 cases; pairwise-only checking missed 576 risky placements |
| Partitioned operation (§13) | When the east and west notices cannot both be released, disconnected operation must hold back either the east task or both west tasks; with seven equally weighted request types the total task value is 24 vs. 20, against 33 when every request can be chosen centrally |

The follow-up novelty and reproduction study ([@messagelab_novelty]) **withdraws any claim that Proposition 4 is an independent mathematical first**: the condition follows from an existing fact about joins of abstract simplicial complexes (Dao et al., Proposition 4.27 and the preceding sentence). It treats Propositions 2 and 3 as applications of existing properties, finds substantial overlap with prior work on cumulative inference across recipients, and reproduced the 192 and 576 counts. It recommends framing the contribution around *which execution records must be grouped as one observation for a policy to hold*, and found no basis for a world-first claim.

The same study adds a sender-selection experiment: across 618,240 combinations, 15,360 passed the checks on sender alone and on body alone but violated the joint check; in 6,336 of those, the two original answers were also safe together and the body was identical in every state to the case where one fixed agent always sent. The Agent Message Lab shows one such case: sender alone or body alone gives a maximum guessing probability of 50%, together 100% for certain observations, and 50% again when the sender is fixed to one agent ([@messagelab]). The study confines this case to settings where the assignment reads information beyond the pre-planned answers.
