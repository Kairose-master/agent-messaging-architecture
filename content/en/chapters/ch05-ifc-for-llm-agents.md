---
title: "Chapter 5. Information Flow in LLM Agents: Injection, Isolation, and Session Separation"
slug: "ch05-ifc-for-llm-agents"
lang: "en"
order: 5
diagrams: ["D3"]
---

# Chapter 5. Information Flow in LLM Agents: Injection, Isolation, and Session Separation

Writing "do not reveal confidential information in external rooms" inside a system prompt is not a security control. A large language model processes system instructions and untrusted external text inside the same attention space. Applying the classical IFC principles of [[ch04-classical-ifc|Chapter 4]] to LLM agents requires **deterministic enforcement outside the model**, mediated by the host runtime rather than probabilistic alignment inside the weights.

This chapter traces the progression from formalizing [[indirect-prompt-injection|indirect prompt injection]] through the [[dual-llm-pattern|Dual LLM pattern]], execution isolation (IsolateGPT), capability and privilege control ([[camel|CaMeL]], Progent), IFC-backed runtimes ([[fides|FIDES]], RTBAS), and [[read-write-session-separation|read/write session separation]]. It concludes with an honest accounting of where classical BLP breaks down on free-form LLM prose.

## 5.1 Formalizing Indirect Prompt Injection

After Greshake et al. ([@greshake2023]) demonstrated real-world compromise of LLM-integrated applications via indirect prompt injection, Liu et al. ([@liu2024]) formalized and benchmarked prompt injection attacks and defenses. Their central finding is unambiguous: **input sanitization, delimiter framing, and prompt-level guardrails repeatedly fail against adaptive attacks.**

The flaw is structural—the natural-language analogue of mixing code and data in the same address space. Durable defense must separate control flow from untrusted data flow at the architectural level.

## 5.2 The Dual LLM Pattern: Privileged vs. Quarantined Models

Willison ([@willison2023]) articulated the **[[dual-llm-pattern|Dual LLM pattern]]**, the cleanest early blueprint for structural separation:

- **Privileged LLM:** Receives only trusted owner instructions and holds tool-calling capabilities. It never directly inspects raw untrusted external text.
- **Quarantined LLM:** Reads untrusted inputs (emails, web pages, peer-room messages) to summarize or extract structured fields, but holds zero tool capabilities. Its outputs are passed back only as opaque symbolic handles (e.g., `$VAR1`).

This pattern directly translates [[biba|Biba]]'s **No Read Down** into agent engineering. Its known weakness is re-contamination: if the privileged LLM later dereferences and branches on natural-language prose returned by the quarantined LLM, the control plane is exposed once again.

## 5.3 Design Patterns and Their Guarantees

Beurer-Kellner et al. ([@beurer2025]) cataloged six architectural design patterns for securing LLM agents against prompt injection—including Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, and Context-Minimization.

Their taxonomy highlights a fundamental engineering trade-off: **generality vs. deterministic security guarantees.** Fixing the entire tool execution plan before reading untrusted data (Plan-Then-Execute) strongly prevents control-flow hijacking, yet multi-turn agentic messaging often requires deciding *which* local context to check only after reading a teammate's question. Practical messaging architectures therefore combine **strict isolation by default** with **explicitly gated escalation paths**.

## 5.4 Execution Isolation: IsolateGPT (Formerly SecGPT)

Wu et al. ([@wu2025]) introduced **IsolateGPT** (originally released on arXiv v1 as *SecGPT* and published at NDSS 2025), an execution isolation architecture for LLM-based agentic systems.

IsolateGPT runs third-party apps or external contexts inside isolated **spokes**, mediating all hub-to-spoke and spoke-to-spoke interactions through a **deterministic rule-based hub operator**. This directly mirrors the process-isolation ethos of [[asbestos-histar-flume|Asbestos and HiStar]]. Mapped onto agentic messaging, each external peer room maps to an isolated spoke while the local host main process acts as the deterministic hub operator.

## 5.5 Capability and Privilege Control: CaMeL and Progent

Recent systems move beyond coarse process isolation toward fine-grained dataflow and privilege enforcement:

- **[[camel|CaMeL]] ([@debenedetti2025]):** Debenedetti et al. elevate the Dual LLM insight into a language-runtime design. A privileged model compiles the user's trusted query into a restricted Python control-flow program, while values produced from untrusted data carry **capability metadata** (provenance and allowed readers) across a dataflow graph. Before any tool executes, a deterministic policy engine checks argument capabilities, preventing exfiltration even if a quarantined model is injected.
- **Progent ([@shi2025]):** Shi et al. introduce a dynamic privilege-control policy language for agent tool invocations, enforcing least privilege per task and blocking or substituting out-of-policy calls at runtime.

## 5.6 IFC-Backed Runtimes: FIDES, RTBAS, and the LLMbda Calculus

Several recent efforts embed classical [[information-flow-control|IFC]] labels directly into agent execution:

- **[[fides|FIDES]] ([@costa2025]):** Costa et al. attach both confidentiality and integrity labels across planner and tool execution. Untrusted external text introduces low-integrity taint, while private reads propagate high-confidentiality labels that block unauthorized outbound sinks.
- **RTBAS ([@zhong2025]):** Zhong et al. combine information-flow tracking with runtime defenses to simultaneously mitigate prompt injection and privacy leakage.
- **The LLMbda Calculus ([@garby2026]):** Garby, Gordon, and Sands formalize AI agents, conversations, and information flow as a formal calculus, providing a rigorous semantic foundation for reasoning about conversational security properties.

| System / Pattern | Core Mechanism | Primary Threat | Main Trade-Off |
|---|---|---|---|
| Dual LLM ([@willison2023]) | Privileged / quarantined split | Control-flow hijacking | Re-contamination if handles are dereferenced |
| IsolateGPT ([@wu2025]) | Hub-and-spoke execution isolation | Cross-app taint & leakage | Inter-spoke mediation overhead |
| CaMeL ([@debenedetti2025]) | Control/data split + capabilities | Indirect injection & exfiltration | Constrains open-ended dynamic exploration |
| Progent ([@shi2025]) | Dynamic least-privilege policies | Over-privileged tool calls | Policy authoring and maintenance cost |
| FIDES ([@costa2025]) | Confidentiality & integrity IFC | Injection + data leakage | Risk of label creep blocking useful replies |
| RTBAS ([@zhong2025]) | Flow tracking + runtime checks | Injection + privacy leakage | Precision vs. utility balance |

## 5.7 Read/Write Session Separation

Distilling this literature into an operational pattern for agentic messaging yields **[[read-write-session-separation|read/write session separation]]**:

1. **Local Read Session (High Confidentiality, High Integrity):** Reads the owner's private notes, repositories, and chat history to assemble evidence or draft a reply. Under the [[star-property|★-property]], this session **has no tool capable of writing directly to external peer rooms**.
2. **External Peer-Room Session (Low Confidentiality, Low Integrity):** Ingests incoming peer-room messages and runs in a **context-free isolated session**—zero access to local memory, local files, or privileged MCP tools—enforcing [[biba|Biba]]'s No Write Up structurally.
3. **[[t2-approval-gate|T2 Declassification Gate]]:** Whenever a draft synthesized from local context must cross into an external peer room, it passes through a deterministic owner-approval boundary that surfaces the exact outbound text and its attached sources before transmission.

{{diagram:D3}}

## 5.8 Dynamic Evaluation: AgentDojo

Static prompt benchmarks fail to capture multi-step tool state. Debenedetti et al. ([@debenedetti2024]) built **AgentDojo**, a dynamic environment spanning email, calendar, banking, and workspace tools that evaluates both **security** (attack success rate) and **utility** (benign task completion). Its practical lesson is blunt: any defense that destroys benign utility gets disabled by users. Information-flow boundaries must be engineered alongside usable escalation paths.

## 5.9 Where Classical BLP Breaks Down on LLM Text

Here we must refine the original seed essay honestly. Enforcing BLP's ★-property at the **session level** (a session that read confidential data cannot write externally) is deterministic and practical. Attempting to enforce fine-grained BLP labels at the **sentence level** inside free-form LLM output runs into three hard barriers:

1. **No deterministic sentence-level attribution:** Given fifty documents in a context window, no current mechanism reliably proves which specific confidential tokens causally influenced a given output sentence.
2. **Unreliability of LLM self-classification:** Asking a model "does your own reply leak private context?" fails under both injection and hallucination—precisely why the [[botark-peersync|BotArk PeerSync]] maintainer noted in [@botark_i195] that LLMs cannot reliably self-classify leakage.
3. **Label creep:** Strict session-level BLP without escape hatches paralyzes collaboration; touching one line of local context permanently silences the session in every external room.

Pure isolation prevents collaboration; pure prompt filtering prevents security. [[ch06-declassification-and-causal-logs|Chapter 6]] resolves this tension through two complementary mechanisms: **explicit [[declassification|declassification]]** and **[[causal-log|auditable causal logs]]**.
