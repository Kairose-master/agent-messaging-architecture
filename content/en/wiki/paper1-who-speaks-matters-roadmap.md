---
title: "Paper 1 Strategic Pivot: Who Speaks Matters Five-Step Roadmap (2026-12-21)"
slug: "paper1-who-speaks-matters-roadmap"
lang: "en"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents", "ch09-principles-and-open-problems"]
---

# Paper 1 Strategic Pivot: *Who Speaks Matters* Five-Step Roadmap (2026-12-21)

> **Definition:** The official execution baseline for Paper 1 (*Who Speaks Matters*, the sender-selection channel), adopted on 2026-12-21. It moves the center of the research away from accumulating artifacts quickly and toward finding out whether the assumptions of the proofs hold or break in front of real LLMs. This page records **plans and the scope of claims**; it lists no result numbers for steps that have not yet been executed and verified.

## 1. Separating Paper 1 and Paper 2

- **Paper 1 (*Who Speaks Matters*):** focuses on how "who speaks" (sender selection) breaks payload IFC in multi-owner agent rooms, and on restoring it through oblivious scheduling.
- **Paper 2 (federated agent messaging, `H-24`–`H-55`):** deferred until Paper 1 has been submitted. The existing wiki entries from H-24 onward, with their proofs and measurements, are kept as they are but are not part of the Paper 1 text.
- **AC-7 (token and latent messaging testbed):** likewise deferred until after Paper 1 submission. If the E1 experiment below finds a label-incompleteness counterexample, it leads directly into the AC-7 line.

## 2. Five-Step Execution Roadmap

| Step | Content | Reporting rule |
|---|---|---|
| **Step 1** | Make Paper 1 narrow and sharp (12–13 pages) | Single focus on the sender-selection channel |
| **Step 2** | Two key empirical studies that proofs cannot answer (E2, E1) | Cite results only from committed real-LLM runs |
| **Step 3** | BotArk PeerSync shadow mode (E3) | Kept distinct from synthetic-scenario numbers until real traffic is measured |
| **Step 4** | External validation structure | Public badge, independent oracle, endorsement |
| **Step 5** | Defer extensions | Paper 2 and AC-7 after Paper 1 submission |

### Step 1 — Make Paper 1 narrow and sharp (12–13 pages)

Concentrate on the sender-selection channel and bundle:

- `T1.1`: the sender-selection distinguishability counterexample.
- `T1.2`: the **break/restore pair** — preserving the sender lets the redacting monitor break noninterference, and oblivious scheduling restores it.
- `T1.3`: the finite posterior bound.
- Rust `ac-kernel`: differential conformance of the enforcement kernel.
- `AML-001` (`reps=5`) with circularity removed: the re-measurement after removing the loop in which the evaluator repeats the defense decision.

### Strict separation of evidence grades (`L`/`R`/`E`/`C`)

| Grade | Criterion in Paper 1 |
|---|---|
| **L** | Lean 4 machine-checked (`0 sorry`, `0 custom axioms`) |
| **R** | Rust `ac-kernel` differential agreement, and the Track B four-world Bayesian model check (`realizedInferenceGain`) |
| **E** | **Only pure real-LLM experiments** (Track A and E1/E2/E3) |
| **C** | Unverified conjecture or plan |

Track B model-check results are simulations, so they are graded `R`, not `E`; `E` is reserved for experiments that run an actual model. Grade labels in the existing [[lean-theorem-traceability|theorem traceability table]] will be re-checked against this rule.

### Step 2 — Two key empirical studies that proofs cannot answer

- **E2 (real-LLM attacker experiment):** a real LLM acts as recipient and attacker and tries to guess the secret from passed messages and sender patterns alone. We test whether its actual inference accuracy and posterior stay within the proven formal bound (`T1.3`) or break it.
- **E1 (label-incompleteness experiment):** an independent judge looks for secrets leaking through paraphrase or implication in real-LLM messages that B2/B3 passed.
- Agreement with the theory supports it; disagreement is itself a counterexample discovery and leads into AC-7. Either outcome is recorded without omission.

### Step 3 — Unique asset: BotArk PeerSync shadow mode (E3)

On real `PeerSync` traffic (personal data de-identified and synthesized), the kernel runs in **record-only mode** to measure real-world false-block rates and utility cost. The false-block rate of 0.0% reported so far was measured on synthetic scenarios, so this measurement replaces it or is reported alongside it, clearly distinguished. Background: [[botark-peersync]].

### Step 4 — External validation structure

- A public GitHub Actions **Lean CI passing badge**.
- An **independent oracle**, written separately from the code authors (by an external reviewer or an independent agent).
- Early securing of **arXiv endorsement** and external reviewers or co-authors.

These break the loop in which agent-produced results are validated by agents.

### Step 5 — Defer extensions

Paper 2 (federated agent messaging, `H-24`–`H-55`) and AC-7 (token and latent messaging testbed) are postponed until Paper 1 has been submitted.

## 3. Defensible Novelty Scope and Related-Work Comparison Principle

**Adopted novelty claim:**

> "We machine-verify that sender selection breaks payload IFC in multi-owner agent communication and that oblivious scheduling restores it, and we implement this in a kernel that also covers revocation, epochs, and approval."

**Prohibited overclaim:** broad claims such as "the first Lean-verified agent IFC kernel" are dropped.

The related-work section compares against each of the following competing and prior works. Full bibliographic details (authors, year, venue, identifier) for these works are **currently undergoing verification against the primary sources**, so this page gives only names and scope.

| Prior / competing work (name and scope) | Comparison principle for Paper 1 |
|---|---|
| **LLMbda Calculus** — termination-insensitive probabilistic noninterference (TIPNI) for conversational agents, mechanized in Lean 4 | Contrast directly: single label lattice vs. multi-owner rooms, and absence vs. presence of a sender-identity channel |
| **Agenra** — stateful LLM agent authorization with a proof-carrying compiled Lean core that checks real calls | Compare coverage of inter-agent messaging, cumulative recipient observation, the sender channel, and revocation/epoch models |
| ***Don't Judge an Agent by Its Messages*** — private-state leakage under passive monitoring of agent communication | Acknowledge that "selection leaks" as a broad idea is known, and state the difference from formalizing sender selection in multi-owner rooms |
| ***Despite Instructions*** — frontier agents improvising covert channels at test time | Compare as selection/covert-channel work |
| **2026 routing-metadata studies** — leakage through routing metadata such as which agent is contacted and what is selected | Compare as selection/routing-channel work and check whether they prove an oblivious-scheduling defense |
| **Kenthapadi et al.** — denials leak information, and simulatable auditing | Must be cited when discussing silence/refusal signal leakage (H-06) |

This comparison does not establish priority, so a systematic literature review will be carried out once more before submission.

## 4. Three Tasks for Promotion to the Top-Four Venues (IEEE S&P / ACM CCS / USENIX Security / NDSS)

The expected reviewer objection is that "it is already known that selection leaks information, sender identity is only a special case, and the counterexample theorem is a small result closed by `decide` on four concrete worlds." The tasks to overcome it:

1. **General Lean 4 necessary-and-sufficient theorem (`iff`):** beyond the four-world `decide` counterexample and the equal-length, all-high restoration, prove by structural induction (`0 sorry`), for arbitrary mixed (public + secret) traces of arbitrary length, that *"multi-owner room TINI ⇔ the sender schedule is independent of the secret."*
2. **Realistic AutoGen-style attack demonstration:** in the LLM next-speaker selection pattern of AutoGen `GroupChat`/`SelectorGroupChat`, demonstrate that a real-LLM attacker recovers the secret from speaker selection alone, with **zero bytes of the secret in the payload** (integrated with E2).
3. **Honest quantification of the cost of oblivious scheduling:** transparently measure the drop in task success rate, extra turns, and latency when oblivious scheduling replaces adaptive speaker selection (together with BotArk PeerSync shadow mode).

All three tasks are at the planning stage; completion is updated only after the corresponding proofs and measurements are committed to the repositories.

## Related Wiki Entries
- [[aml-001-ollama-empirical]]
- [[lean-theorem-traceability]]
- [[botark-peersync]]
- [[information-flow-control]]
- [[h24-federated-epoch-aml-008]]
