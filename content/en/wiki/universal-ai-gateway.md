---
title: "Universal AI Gateway (Case Study)"
slug: "universal-ai-gateway"
lang: "en"
category: "Case Study"
chapters: ["ch05-ifc-for-llm-agents","ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# Universal AI Gateway (Case Study)

> **Definition:** The public repository `Kairose-master/universal-ai-gateway` (MIT) is an executable gateway that mediates an assistant AI's memory, tool, payment, and message calls through a single enforcement boundary, implementing BLP/Biba labels, session taint tracking, read/write session separation, T2 owner approval gates, and single-use capabilities with automated tests ([@universal_ai_gateway]).

## Role in This Book

This entry connects the conceptual gateway patterns in [[ch08-case-study-peersync|Chapter 8]] §8.6 to concrete modules, symbols, and tests. The reverse cross-reference inside the gateway repository lives at `docs/agent-messaging-link.md`. Whereas [[botark-peersync|BotArk PeerSync]] starts from multi-owner peer transport and room isolation, `universal-ai-gateway` starts from single-gateway tool and memory enforcement for one owner (plus a fixed three-owner local demo).

## Concept-to-Implementation Mapping

| Concept in This Book | What `universal-ai-gateway` Does | File & Symbol | Verifying Tests | Status |
|---|---|---|---|---|
| [[bell-lapadula]] · [[star-property]] · [[lattice-model]] | Enforces a 3-level confidentiality lattice (`L1_TEAM < L2_ACQUAINTANCE < L3_PRIVATE`; active MVP lattice uses `L1_TEAM` and `L3_PRIVATE`), computing joins with `join_labels` and rejecting `NO_READ_UP` and `NO_WRITE_DOWN`. | `gateway/gateway/types.py` (`ConfLevel`), `gateway/gateway/labels.py` (`Label`, `join_labels`, `flows_to`, `read_reason`, `write_reason`) | `gateway/tests/test_s14_blp_properties.py`, `test_s1_properties.py`, `test_s2_properties.py` | Implemented |
| [[biba]] · [[provenance]] | Automatically downgrades `Provenance.EXTERNAL` inputs to `IntegLevel.LOW`, blocking in-place overwrites (`NO_WRITE_UP`) and low-integrity high-risk calls (`LOW_INTEGRITY_T2`, `LOW_INTEGRITY_CONTROL`). | `gateway/gateway/labels.py` (`Label.__post_init__`, `write_reason`), `gateway/gateway/policy.py` (`evaluate`), `gateway/gateway/enforce.py` (`_raise_external_taint`) | `gateway/tests/test_s2_properties.py`, `test_s3_properties.py`, `test_s14_blp_properties.py` | Implemented |
| [[taint-tracking]] | Accumulates per-actor (and per-session) `Taint` tracking the confidentiality upper bound and integrity lower bound of observed data, checked before outbound writes and sends. | `gateway/gateway/labels.py` (`Taint`), `gateway/gateway/enforce.py` (`Gateway.taint`, `session_taint`, `actor_taint`), `mesh/gateway_node.py` (`taint_report`) | `gateway/tests/test_s1_properties.py`, `test_s2_properties.py`, `live/test_c4_session_split.py` | Implemented |
| [[read-write-session-separation]] | `LiveGateway._session_of` isolates taint by signed node `session` (`read`/`write`) and attaches `read_session_integ` caveats to write-session T2 pending actions. (The base demo `Gateway` uses a single session.) | `gateway/gateway/live.py` (`LiveGateway._session_of`), `gateway/gateway/enforce.py` (`Gateway.session_taint`) | `gateway/tests/live/test_c4_session_split.py`, `live/test_c4_owner_review_session.py` | Implemented |
| [[declassification]] | Extracts availability bits via deterministic rule `busyfree-bits.v1`, or holds (`HELD_PENDING_DECLASSIFICATION`) until an Ed25519 owner signature approves release. | `gateway/gateway/policy.py` (`BUSYFREE_RULE`, `busyfree_bits`, `declassification_reason`), `mesh/gateway_node.py` (`GatewayNode.declassify`) | `gateway/tests/test_s1_properties.py`, `test_c11_leak_bits.py`, `mesh/tests/test_flow.py` | Implemented |
| [[t2-approval-gate]] · [[owner-approval-gate]] | Halts high-risk calls with `PENDING_OWNER_APPROVAL` and executes only after verifying `action_hash`, owner Ed25519 signature, expiry sequence, pending caps, and rate limits. | `gateway/gateway/approval.py` (`action_hash`, `verify_approval`, `PendingStore`, `ApprovalService`), `gateway/gateway/enforce.py` (`Gateway.grant`), `gateway/gateway/owner_keys.py` | `gateway/tests/test_approval.py`, `test_s3_properties.py`, `live/test_c8_owner_keys.py` | Implemented |
| [[camel|Capabilities]] & Signed Plan IR | Issues single-use `Capability` tokens (`uses=1`, expiry, resource/amount/hash caveats), validates signed `PlanIR` transitions, dual-evaluates Cedar + `policy.py` (`POLICY_MISMATCH`), and denies execution to the orchestrator (`ORCHESTRATOR_NO_EXEC`). | `gateway/gateway/approval.py` (`Capability`, `CapabilityStore`), `gateway/gateway/plan_ir.py` (`PlanIR`), `gateway/gateway/cedar_runtime.py` (`authorize`), `gateway/gateway/orchestrator.py` | `gateway/tests/test_approval.py`, `test_cedar_properties.py`, `test_c1_properties.py`, `live/test_c16_orchestrator.py` | Implemented |
| [[confinement-problem]] · [[indirect-prompt-injection]] | Blocks direct browser and HTTP calls (`NO_DIRECT_BROWSER`, `NO_DIRECT_HTTP`), enforces connector allowlists and external MCP definition-hash pinning (`EXTERNAL_MCP_DEFINITION_CHANGED`), and supports memory quarantine (`quarantine_and_revoke`). | `gateway/gateway/types.py` (`direct_access_reason`), `gateway/gateway/connectors.py`, `gateway/gateway/external_mcp.py`, `gateway/gateway/enforce.py` (`quarantine_and_revoke`) | `gateway/tests/test_s2_properties.py`, `test_mcp_properties.py`, `test_host_check.py` | Implemented |
| Payment Binding (x402 + T2 Approval) | Allows testnet and mock networks only (rejects mainnet) and binds the T2 approval's amount, payee, and network hash (`approval_terms_hash`) to the x402 payment nonce. | `gateway/gateway/x402_binding.py` (`network_decision`, `approval_terms_hash`, `payment_nonce`, `X402Session`) | `gateway/tests/test_x402_binding.py`, `test_scenario_b3.py`, `x402/test_properties.py` | Implemented |
| [[causal-log]] | Implements a linear SHA-256 hash chain (`audit_root`), forbids secret/raw keys (`FORBIDDEN_KEYS`), fails closed on sink errors, and links send↔ack via 1-hop `peer_record_hash`, but lacks a multi-parent context-window Provenance DAG. | `gateway/gateway/audit.py` (`AuditLog`, `chain_hash`, `verify_chain`), `gateway/gateway/audit_file.py`, `mesh/gateway_node.py` (`message_ack`) | `gateway/tests/live/test_audit_persist.py`, `mesh/tests/test_message_props.py` | Implemented differently |
| [[agentic-messaging]] · Replay Protection | A single mesh gateway node (`:9100`) verifies signed `mesh.message.send`/`ack` intents, rejects replays via `used_intents` (`409 replay`), and checks sender No Write Down; lacks receiver auto-taint and decentralized peer exchange. | `mesh/messaging.py` (`valid_message_intent`, `new_message`), `mesh/gateway_node.py` (`message_send`, `message_inbox`, `message_ack`) | `mesh/tests/test_message_props.py`, `mesh/tests/test_scenario_m10.py` | Partial |
| [[noise-xx]] · [[double-ratchet]] · [[mls]] | Uses local HTTP, static connection tokens, and payload-level Ed25519 signatures only; no E2EE transport layer. | — | — | Absent |
| [[owner-signed-roster]] · [[bot-cert]] · [[peer-room-isolation]] · [[bot-loop-prevention]] | Uses three fixed owners (`owner-A/B/C`) and static topology key tables; no dynamic roster, bot delegation certificates, context-free peer-room isolation, or bot-loop state machine. | — | — | Absent |
| [[decentralized-label-model]] · Joint Observation · Cross-Hop Revocation | Supports original-author revocation on the shared node (`mesh/shared_node.py`), but has no joint-observation release ledger or multi-hop revocation across distributed peers. | `mesh/shared_node.py` (`SharedNode`, `REVOKE_TOOL`) | `mesh/tests/test_shared_commit.py` | Absent |

Across 14 concepts: **9 implemented**, **1 partial**, **1 implemented differently**, and **3 absent**.

## Core Gaps Against Multi-Principal Agent Messaging

1. **No cryptographic transport or dynamic identity:** Local HTTP with static tokens and topology key maps cannot support dynamic cross-account peer membership or revocation ([[ch07-transport-and-identity|Chapter 7]]).
2. **Linear audit chain vs. multi-parent causal DAG:** `AuditLog` proves sequential tamper-evidence, but cannot directly replay which combination of inbound peer messages and local memory reads caused a specific outbound reply ([[causal-log]]).
3. **No room isolation, loop prevention, or joint observation:** Default context-free [[peer-room-isolation|peer-room isolation]], [[bot-loop-prevention|bot-loop prevention]], and joint-observation release planning ([[ch06-declassification-and-causal-logs|Chapter 6]] §6.8) are outside the gateway's current scope.

## [Design Proposal · Not Implemented] Routing Incoming Agent Messages Through the Gateway

> The pipeline below is a **design proposal** for connecting the two architectures and is not currently implemented in `universal-ai-gateway`.

An incoming peer message would traverse six stages: **sender identity & transport check** (Noise XX static key + owner-signed roster/`BotCert` + hop budget) → **initial labeling** (room/peer `ConfLevel`, `IntegLevel.LOW`, `Provenance.EXTERNAL`) → **read-session taint propagation** (isolated from write sessions) → **dual policy evaluation** (Cedar + `policy.py`) → **T2 owner approval & single-use Capability** (for outbound replies, payments, or downgrades) → **receipt back into a causal DAG** (recording `parents[]` linking inbound, read, approval, and send hashes). Label downgrade, `LiveGateway` read/write session splitting, dual policy evaluation, Ed25519 T2 approval with single-use capabilities, and signed mesh intents with replay checks already exist; what must be added are a Noise XX/roster/loop adapter, an automatic `read`-taint hook on `message_inbox`, and an optional multi-parent `parents[]` schema on `AuditLog`.

## Related Chapters
- [[ch05-ifc-for-llm-agents]]
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]
- [[ch09-principles-and-open-problems]]

## Related Wiki Entries
- [[botark-peersync]]
- [[t2-approval-gate]]
- [[read-write-session-separation]]
- [[declassification]]
- [[causal-log]]
- [[confinement-problem]]

## References
[@universal_ai_gateway]
