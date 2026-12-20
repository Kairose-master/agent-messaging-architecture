---
title: "Chapter 4. The Return of Classical Information Flow Control"
slug: "ch04-classical-ifc"
lang: "en"
order: 4
---

# Chapter 4. The Return of Classical Information Flow Control

Discussions of agent security repeatedly stall because practitioners conflate **access control** with **[[information-flow-control|information flow control (IFC)]]**. Access control answers a point-in-time question: *is agent $A$ permitted to read file $F$?* If an agent is authorized to read its owner's private notes **and** authorized to post replies in an external collaboration room, a standard access control list (ACL) approves both operations. When private notes leak into the external room, no ACL rule was violated.

Information flow control asks a strictly stronger question: **once data has been read, where is the information derived from it allowed to propagate?** This chapter extracts the formal machinery from fifty years of classical IFC and operating systems security that directly governs multi-principal agent runtimes.

## 4.1 Access Control vs. Information Flow Control

Access control mediates individual operations in isolation. IFC enforces an end-to-end invariant over data propagation across operations:

- Access control permits execution whenever $\text{CanRead}(s, o) \land \text{CanWrite}(s, o')$ holds.
- Information flow control observes that reading $o$ and writing $o'$ creates a flow $o \to o'$, and requires the security policy to allow that flow: $\text{label}(o) \sqsubseteq \text{label}(o')$.

In multi-principal agentic messaging, the same agent ecosystem must routinely consult private local context and communicate with external rooms. Access control alone cannot express constraints on the *composition* of those two capabilities.

## 4.2 Bell–LaPadula: Simple Security and the ★-Property

The **[[bell-lapadula|Bell–LaPadula (BLP) model]]** ([@bell1976]) formalized **confidentiality** in multilevel security (MLS) systems by assigning security levels $L(s)$ to subjects and $L(o)$ to objects under two core invariants:

1. **Simple Security Property ("No Read Up"):**
   $$s \text{ may read } o \implies L(o) \sqsubseteq L(s)$$
   A low-clearance subject cannot read a high-confidentiality object.
2. **[[star-property|★-Property ("No Write Down")]]:**
   $$s \text{ may write } o \implies L(s) \sqsubseteq L(o)$$
   A subject (or active session) that has read high-confidentiality data ($H$) cannot write to a lower-confidentiality object or channel ($L$).

For agentic messaging, the **★-property** is the decisive primitive. The instant an agent session ingests private local notes or internal company documents ($H$), its effective clearance rises to $H$. Under No Write Down, that session is structurally prohibited from emitting messages to an external peer room ($L$). Confidentiality no longer depends on hoping the LLM obeys "do not mention secrets" in a system prompt; the read history itself disables the outbound write path.

## 4.3 Denning's Lattice Model

Denning ([@denning1976]) generalized linear military hierarchies into a **[[lattice-model|security lattice]]** $langle mathcal{L}, sqsubseteq, sqcup, sqcap 
angle$:

- $\mathcal{L}$: a finite set of security classes (labels);
- $\sqsubseteq$: a partial order denoting permitted flows;
- $\sqcup$ (join / least upper bound): the combined label assigned when values from two sources interact, $L(x) \sqcup L(y)$;
- $\sqcap$ (meet / greatest lower bound): the shared lower bound of two labels.

Lattices matter for agent systems because organizational confidentiality is rarely a single linear ladder. Context for Client A ($C_A$) and context for Client B ($C_B$) are **incomparable** compartments ($C_A \not\sqsubseteq C_B$ and $C_B \not\sqsubseteq C_A$). An agent session that reads both acquires label $C_A \sqcup C_B$, which flows into neither Client A's room nor Client B's room without explicit intervention.

## 4.4 Biba Integrity: The Dual of Confidentiality

Confidentiality asks whether secrets leak out; **integrity** asks whether untrusted inputs corrupt trusted state or control flow. Biba ([@biba1977]) formulated the **[[biba|Biba integrity model]]** as the exact mathematical dual of BLP over integrity levels $I(\cdot)$:

1. **Simple Integrity Property ("No Read Down"):**
   $$s \text{ may read } o \implies I(s) \sqsubseteq I(o)$$
   A high-integrity subject (such as a session authorized to mutate local files or call privileged MCP tools) must not directly ingest low-integrity external data.
2. **Integrity ★-Property ("No Write Up"):**
   $$s \text{ may write } o \implies I(o) \sqsubseteq I(s)$$
   A session tainted by low-integrity external input cannot write directly into high-integrity local memory, configuration, or privileged tool state.

In LLM agent security, Biba's dual directly expresses the structural defense against **[[indirect-prompt-injection|indirect prompt injection]]**. Messages arriving from an external peer room carry low integrity ($I_{\text{low}}$). Letting a session that read $I_{\text{low}}$ text update the owner's trusted long-term memory ($I_{\text{high}}$) or trigger local write tools violates No Write Up.

## 4.5 Lampson's Confinement Problem

Lampson ([@lampson1973]) framed the **[[confinement-problem|confinement problem]]**, categorizing the channels through which an untrusted program handling sensitive data can leak it: legitimate channels, storage channels, and **covert channels** (such as timing or whether a response occurs at all).

Covert channels remain unavoidable in agent messaging. Even if an agent cannot emit confidential prose directly into a peer room, a compromised model could theoretically modulate response latency or choose whether to react to a message to leak bits of information. Absolute noninterference is therefore unattainable in practical collaborative systems; the engineering goal is to close high-bandwidth storage and legitimate channels structurally while bounding residual leakage with audit logs and execution budgets.

## 4.6 Decentralized Information Flow Control (DIFC) and the DLM

Classical BLP and Biba assume a central security administrator who defines all labels. Multi-principal agent collaboration has no single central administrator—each user owns their own local data and policies.

Myers and Liskov ([@myers1997], [@myers2000]) solved this mismatch with **[[difc|Decentralized Information Flow Control (DIFC)]]** and the **[[decentralized-label-model|Decentralized Label Model (DLM)]]**. In DLM, a label is a set of owner-specified reader policies:

$$
L = { o_1 : r_{1,1}, r_{1,2}, \dots ; ; o_2 : r_{2,1}, \dots }
$$

Crucially, **only a policy's owner can relax ([[declassification|declassify]]) their own constraint**. Combining data owned by $o_1$ and $o_2$ preserves both owners' reader restrictions; $o_1$ declassifying their component never weakens $o_2$'s policy. This maps one-to-one onto cross-account agent rooms where every participant retains unilateral sovereignty over their local data.

## 4.7 Language-Based IFC and Taint Tracking

Sabelfeld and Myers ([@sabelfeld2003]) surveyed **language-based information-flow security**, distinguishing **explicit flows** (direct copying, `low = high`) from **implicit flows** (control-flow dependencies, `if (high == 1) low = 1;`).

Dynamic **[[taint-tracking|taint tracking]]** attaches provenance or trust tags to values at runtime and propagates them across operations. While taint tracking is easier to retrofit onto existing runtimes than static type-based IFC, it misses implicit flows—and inside an LLM, every output token is a statistical function of the entire context window. Even so, enforcing a structural taint boundary at the host runtime prevents untrusted peer text from silently crossing into trusted prompt templates or tool dispatchers.

## 4.8 OS-Level DIFC: Asbestos, HiStar, and Flume

Three landmark operating systems moved DIFC out of specialized programming languages and into OS-level isolation boundaries—providing direct blueprints for modern agent runtimes:

| System | Core Mechanism | Lesson for Agent Runtimes |
|---|---|---|
| **Asbestos** ([@efstathopoulos2005]) | Event processes and dynamic contamination labels isolating per-user web state | Isolate agent contexts per peer room or sender dynamically |
| **HiStar** ([@zeldovich2006]) | Small trusted kernel enforcing explicit labels over threads, segments, and gates | Treat the LLM as untrusted code; keep label enforcement in a small deterministic host |
| **Flume** ([@krohn2007]) | User-space reference monitor implementing DIFC atop standard POSIX abstractions | Enforce IFC at a gateway or reference-monitor layer without rewriting the entire stack |

The shared lesson of [[asbestos-histar-flume|Asbestos, HiStar, and Flume]] is architectural discipline: **never trust the complex application logic (then web plugins; now LLMs) to police its own information flows. Enforce boundaries in a small, deterministic reference monitor outside the model.** [[ch05-ifc-for-llm-agents|Chapter 5]] examines how recent LLM security research translates these primitives into concrete agent architectures—and where free-form natural language breaks classical assumptions.
