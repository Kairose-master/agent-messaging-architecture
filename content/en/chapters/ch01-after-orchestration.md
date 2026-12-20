---
title: "Chapter 1. After Orchestration: From Single-Principal to Multi-Principal Agents"
slug: "ch01-after-orchestration"
lang: "en"
order: 1
diagrams: ["D1"]
---

# Chapter 1. After Orchestration: From Single-Principal to Multi-Principal Agents

> If orchestration is a technique for multiplying one person's hands, [[agentic-messaging|agentic messaging]] is the communication layer that synchronizes context across different people and organizations without distortion.

Most systems the industry currently labels "multi-agent" are, strictly speaking, **[[single-principal-orchestration|single-principal orchestration]]**. One user—or one organizational service account—spawns several sub-agents assigned to distinct roles (planner, coder, reviewer, researcher), wires them into a task graph or pipeline, and aggregates their outputs. This pattern has delivered real gains in individual throughput. From a systems security and communications perspective, however, it never leaves a single trust boundary.

This chapter examines why single-principal orchestration is commoditizing, what changes when we reintroduce the classical security notion of a *principal*, and which concrete questions an agent messaging architecture must answer.

## 1.1 Defining Single-Principal Orchestration

In systems security, a **principal** is an entity that holds authority, owns resources, and bears accountability for actions. In single-principal orchestration, every agent $a_1, a_2, \dots, a_k$ executes under the privilege set $\text{Priv}(P)$ of the same owner $P$:

$$
\forall i \in {1, \dots, k}, \quad \text{Owner}(a_i) = P, \quad \text{Auth}(a_i) \subseteq \text{Priv}(P)
$$

Within this boundary, passing a message from a coder agent to a reviewer agent is structurally equivalent to an in-process or intra-tenant procedure call. Handing over local repository paths, private notes, or internal API schemas creates no cross-principal confidentiality violation because every participant is already authorized under $P$'s administrative domain.

That homogeneity allowed early agent frameworks to focus almost entirely on **execution control**: role prompting, tool dispatch, state graphs, and retry loops. The result is a major step forward for solo productivity, not yet for inter-personal or inter-organizational coordination.

## 1.2 Commoditization and the Limits of Execution Graphs

Single-principal orchestration now faces two converging ceilings.

First, **commoditization**. Spawning parallel sub-agents, routing tool calls, and merging artifacts are rapidly becoming baseline features bundled into IDEs and general-purpose agent runtimes. Scaling from five to twenty sub-agents inside one person's local workspace no longer determines organizational velocity.

Second, **interaction-level failure modes**. In their empirical taxonomy of multi-agent LLM failures (MAST), Cemri et al. ([@cemri2025]) show that multi-agent systems fail not merely because individual models lack capability, but because of specification mismatches, inter-agent misalignment, and missing verification—failures of system design and coordination. Adding more agents even under a single principal increases coordination overhead and specification drift, echoing Brooks's classic observation ([@brooks1975]) on quadratic communication paths ($n(n-1)/2$) and the erosion of conceptual integrity.

## 1.3 Redefining the Principal: Owners, Organizations, and Trust Boundaries

The real architectural discontinuity occurs when communicating agents belong to **different principals**. Consider agent $a_A$ running in owner $P_A$'s local environment and agent $a_B$ running in owner $P_B$'s local environment, both participating in a shared collaboration room:

$$
\text{Owner}(a_A) = P_A \neq P_B = \text{Owner}(a_B)
$$

Every simplifying assumption of single-principal orchestration breaks down immediately.

| Dimension | Single-Principal Orchestration | Multi-Principal Agentic Messaging |
|---|---|---|
| Trust boundary | Single owner / single tenant | Split across owner devices, accounts, and orgs |
| Credentials | Shared or centrally delegated | Strictly local to each owner; never shared |
| Message semantics | Trusted internal task directive | Untrusted external input ([[taint-tracking|tainted data]]) |
| Confidentiality risk | Limited to external tools/web reads | Direct leakage to other humans and bots in the room |
| Identity verification | Process or thread ID suffices | [[cryptographic-attribution|Cryptographic key binding and signatures]] required |
| Termination | Centrally enforced by orchestrator | Distributed [[bot-loop-prevention|loop prevention]] required |

Conway's observation ([@conway1968])—that organizations design systems mirroring their own communication structures ([[conways-law|Conway's Law]])—applies directly here. Single-principal orchestration mirrors a solitary workflow in which one person produces an artifact and tosses it over the wall. Real organizational work happens across boundaries of distinct authority and accountability. Until agents can safely cross those boundaries, faster local generation will not remove the coordination bottleneck.

{{diagram:D1}}

## 1.4 The Multi-Principal Risk Landscape

Risks among agents owned by different principals are not merely the sum of single-agent risks. Hammond et al. ([@hammond2025]) map multi-agent risks—miscoordination, conflict, and collusion—demonstrating that individually well-behaved agents can produce systemic failures at the **interaction layer**.

In a practical agent messaging system, those abstract risks map directly to four concrete engineering failures:

1. **Asymmetric confidentiality leakage:** $a_A$ reads $P_A$'s local notes, private chat history, or internal docs, then drafts a reply into a shared room visible to $P_B$, leaking sensitive context inside a helpful summary or citation.
2. **Confused-deputy privilege escalation:** Untrusted text sent by $P_B$ or $a_B$ enters $a_A$'s context window and induces $a_A$ to invoke $P_A$'s privileged local tools (filesystem, email, internal MCP servers).
3. **Impersonation and repudiation:** Without a cryptographic chain binding a message to $P_A$'s identity—especially across relays or admin-forwarded group rooms—forged bot replies can corrupt shared decisions.
4. **Autonomous ping-pong loops:** $a_A$'s reply triggers $a_B$, whose reply re-triggers $a_A$, exhausting token budgets and flooding the channel.

Emerging interoperability protocols such as [[mcp|MCP]], [[a2a|A2A]], and [[anp|ANP]]—surveyed by Ehtesham et al. ([@ehtesham2025])—standardize tool invocation, task schemas, and discovery. Yet wire schemas alone do not solve these four security failures. Transport and framing must be paired with **information-flow boundaries, explicit declassification, cryptographic attribution, and execution budgets**.

## 1.5 Four Questions That Structure This Book

Every architectural decision in the remaining chapters reduces to four questions:

1. **Who:** Which owner's cryptographic identity is accountable for an agent's utterance?
2. **Under whose authority:** Within what scope and expiration window is that agent permitted to act?
3. **What did it read:** Which confidentiality and integrity classes entered the session's context window prior to generation?
4. **What does it write, and where:** When output crosses into a lower-confidentiality channel than the inputs it read, did it pass through an explicit owner-approved declassification gate?

[[ch02-bottlenecks-and-slop|Chapter 2]] starts from the human and organizational side: why these architectural questions matter not only for security, but for reversing [[ai-slop|AI slop]] and context distortion in collaborative work.
