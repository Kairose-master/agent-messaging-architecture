---
title: "Confinement Problem"
slug: "confinement-problem"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Confinement Problem

> **Definition:** Lampson's classic problem of preventing an untrusted program from leaking sensitive inputs over legitimate, storage, or covert channels such as timing ([@lampson1973]).

## Role in This Book
Establishes in Chapters 4 and 9 why absolute noninterference is unrealistic for interactive agent rooms and why high-bandwidth channel closure must be paired with audit logs and budgets.

## Architectural Trade-Offs and Practical Pitfalls
Eliminating covert timing or cadence channels requires constant-rate padding that degrades interactive latency; most deployments focus on closing storage/legitimate leaks first.

## Cross-Channel Delivery-Delay Side-Channels under Joint Observation
Under multi-peer joint observation, **content-only, timing-only, and per-peer checks can all pass a posterior bound (τ = 1/2) while their cross-channel union leaks the secret with probability 1.0** (verified in `agent-message-lab` and `agent-ifc-boundaries`):
- **4-world minimal counterexample:** Even when East reveals one bit in its body and West sends only a constant heartbeat (`"ok"`), if West's delivery or ACK-retry slot adapts to the second secret bit (`fast` vs `retry_slot`), content-only (0.5), timing-only (0.5), and per-peer (0.5) checks all pass while the joint content+timing posterior jumps to **1.0**. Exhaustive censuses confirm **8/36** individually safe 4-world pairs leak across channels, and **576/29,784** pairwise-safe triples over the 70 balanced 8-world parity functions leak in 3-way joint observation.
- **Minimal scheduling invariant (`fixed_cadence`):** Enforcing world-independent constant release and retry slots (`slot_fixed`) is necessary and sufficient for `Safe(P) ⇔ TimedSafe(P)` across arbitrary content-safe schedules. Exhaustive checks yield **0** leaks across all 12 fixed-cadence 4-world pairs and 2,646 8-world triples; in finite-state protocol checking, `fixed_cadence` achieves 0 violations while preserving two-site delivery liveness (unlike symmetric blocking `timed_gate`).

### Handoff Topology & Silence-as-Signal Side Channel (H-06)

Even when payloads are held constant (zero content entropy) and deliveries obey the fixed-cadence invariant (H-01), multi-agent room routing metadata—specifically next-speaker activation (`[HANDOFF]`) and early termination/silence (`[FINAL]`)—can jointly collapse the observer's posterior from `1/2` to `1/1`. Exhaustive cross-language censuses in `agent-ifc-boundaries` and `agent-message-lab` confirm 8/36 pure-metadata leaks on 4 worlds, 16/72 leaks under partial mitigations (`silence_suppressed` or `speaker_masked_only`), and 1,152/67,576 three-way leaks on 8-world parity, whereas enforcing the **oblivious turn-scheduling invariant** (world-independent speaker order + constant padded round horizon) yields 0 leaks and full liveness at a +33.3% mean round overhead.

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[information-flow-control]]
- [[causal-log]]
- [[bot-loop-prevention]]

## References
[@lampson1973]
