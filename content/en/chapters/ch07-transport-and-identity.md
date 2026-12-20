---
title: "Chapter 7. Transport and Identity: Cryptographic Attribution and Loop Prevention"
slug: "ch07-transport-and-identity"
lang: "en"
order: 7
diagrams: ["D5"]
---

# Chapter 7. Transport and Identity: Cryptographic Attribution and Loop Prevention

Information-flow boundaries mean nothing if identities can be spoofed on the wire. In multi-principal agentic messaging, the statement "Alice's bot said X" must not rest on a mutable UI display string (`"Alice's Bot"`); it must rest on **verifiable key binding and owner-signed attribution**. Equally, when autonomous bots share a room, **[[bot-loop-prevention|ping-pong loop prevention]]** cannot be left to prompt etiquette—it must be enforced as a deterministic protocol state machine.

This chapter surveys the transport and protocol stack—[[noise-xx|Noise]], [[double-ratchet|Double Ratchet]], [[mls|MLS]], [[didcomm|DIDComm]], [[anp|ANP]], [[mcp|MCP]], and [[a2a|A2A]]—then specifies [[owner-signed-roster|owner-signed rosters]], [[bot-cert|BotCert]], loop-prevention budgets, and replay protection.

## 7.1 The Noise Protocol Framework and the XX Pattern

Trevor Perrin's **Noise Protocol Framework** ([@perrin2018], Revision 34) builds authenticated key-exchange handshakes from Diffie–Hellman primitives without requiring a heavyweight certificate authority hierarchy. It delivers mutual authentication, forward secrecy, and identity hiding inside a compact state machine.

The **[[noise-xx|Noise XX]]** pattern (e.g., `Noise_XX_25519_AESGCM_SHA256`) completes mutual authentication and transport key derivation in three messages when neither peer knows the other's static public key in advance:

```text
-> e
<- e, ee, s, es
-> s, se
```

1. The initiator transmits an ephemeral key `e`.
2. The responder returns its ephemeral key `e` and encrypted static key `s`, mixing `ee` and `es` DH outputs.
3. The initiator transmits its encrypted static key `s`, mixes `se`, and calls `split()` to derive directional `CipherState` transport keys.

When an out-of-band QR invite already embeds the responder's static key, `Noise_IK` or `Noise_IKpsk2` (binding a one-time invite secret as PSK) provides 1-RTT authentication ([@perrin2018], [@botark_rfc]). Across all patterns, production hardening requires **immutable static-key pinning after pairing**, explicit memory zeroization via `destroy()` on handshake and cipher states, and hard AEAD nonce ceilings that trigger re-handshake well before counter exhaustion ([@botark_pr212], [@botark_pr214]).

## 7.2 End-to-End Messaging Lineage: Double Ratchet and MLS

Agent messaging inherits hard-won cryptographic lessons from human E2EE messengers:

- **[[double-ratchet|Double Ratchet]] ([@perrin2025]):** Specified by Signal (Revision 4), combining symmetric KDF chains with DH ratcheting to provide forward secrecy and post-compromise security for 1:1 asynchronous threads.
- **[[mls|MLS (Messaging Layer Security)]] ([@barnes2023], RFC 9420):** An IETF Standards Track protocol providing $O(\log n)$ group key agreement, membership additions/removals, and epoch-based state transitions for large groups.

For small peer rooms (e.g., up to 16 humans and bots), pairwise fan-out over pinned 1:1 Noise sessions minimizes state complexity and simplifies auditability ([@botark_rfc]). As rooms scale to dozens or hundreds of principals, MLS's TreeKEM group key management becomes the natural transport evolution.

## 7.3 Decentralized Identity: DIDComm and ANP

Cross-organizational agent federation without a central identity provider motivates decentralized identifier (DID) specifications:

- **[[didcomm|DIDComm Messaging]] ([@didcomm], v2.1):** A DIF-ratified specification defining transport-agnostic encrypted message envelopes and mediator routing.
- **[[anp|Agent Network Protocol (ANP)]] ([@anp], v1.2):** Defines `did:wba` identity, agent description/discovery, and direct as well as group E2EE messaging profiles.

## 7.4 Agent Interoperability Protocols: MCP and A2A in Context

In current deployments, the two dominant agent specifications are **[[mcp|MCP (Model Context Protocol)]]** ([@mcp], 2026-07-28 spec) and **[[a2a|A2A (Agent2Agent Protocol)]]** ([@a2a], v1.0.0 spec), surveyed alongside ACP and ANP by Ehtesham et al. ([@ehtesham2025]).

| Protocol | Primary Layer | Core Strength | Gap for Multi-Principal Messaging |
|---|---|---|---|
| **[[fipa-acl-kqml|KQML / FIPA ACL]]** ([@finin1994], [@fipa2002]) | Speech-act semantics | Formalized communicative intent | No crypto identity, IFC, or runtime isolation |
| **[[mcp|MCP]]** ([@mcp]) | Agent ↔ Tool / Resource | Standardized tool & context access | No multi-owner room or cross-principal IFC |
| **[[a2a|A2A]]** ([@a2a]) | Agent ↔ Agent Tasks | Agent Card discovery, async task streaming | E2EE, local declassification, and session isolation left to implementers |
| **[[didcomm|DIDComm]] / [[anp|ANP]]** ([@didcomm], [@anp]) | Decentralized identity & E2EE | IdP-free identity and encrypted envelopes | LLM runtime IFC and owner approval gates remain upper-layer concerns |
| **Noise / MLS PeerSync** ([@perrin2018], [@barnes2023], [@botark_rfc]) | Peer E2EE transport & rooms | Static pinning, local execution, owner attribution | Global open-internet discovery is out of scope |

These layers are orthogonal, not mutually exclusive: **MCP wires an agent to local tools, A2A structures cross-service task delegation, and agentic messaging enforces E2EE transport, owner attribution, and IFC boundaries across human principals.**

## 7.5 Owner-Signed Rosters and Bot Certificates (Design)

When a group room admin forwards a message between two members who have not directly paired, transport encryption (Noise) authenticates only the **forwarding hop**, not the original author. End-to-end **[[cryptographic-attribution|cryptographic attribution]]** must therefore live on the application frame.

The [[botark-peersync|BotArk PeerSync]] RFC ([@botark_rfc]) specifies two **design-stage** primitives (not yet merged as runtime code at the time of inspection):

1. **[[owner-signed-roster|Owner-Signed Roster (RoomRoster)]]:** An epoch-indexed membership and bot directory signed by the room admin's Ed25519 key, chained via `prevHash`. Observing two distinct rosters for the same epoch signals **equivocation**; peers retain the first, surface the conflict, and refuse to merge.
2. **[[bot-cert|Bot Certificate (BotCert)]]:** Bots hold no independent long-term keys. Instead, the owner's Ed25519 key signs both a scoped certificate `{ roomId, botRef, scopes: ["room.reply"], exp }` (expiry $\le 30$ days) and every outbound bot reply frame. Recalling a bot removes its `certId` in the next roster epoch.

To avoid raw scalar reuse, X25519 (Noise static identity) and Ed25519 (roster, certificate, and author signatures) are derived from one vault seed via domain-separated HKDF ([@botark_rfc]).

## 7.6 Bot-to-Bot Ping-Pong Loop Prevention (Design)

When two autonomous bots occupy the same room, Bot A's reply can trigger Bot B, which re-triggers Bot A in an unbounded **ping-pong loop**. Asking models via prompts not to reply twice is brittle under long contexts or injection.

Deterministic loop prevention combines four protocol and runtime guardrails ([@botark_rfc], design stage):

1. **No remote auto-summon by default:** Incoming remote peer messages do not automatically trigger local bot execution; the local owner remains the default summoner.
2. **Monotonic hop count:** Every bot-authored reply increments a `hop` counter; once `hop >= max_hops`, the runtime refuses dispatch.
3. **Rate and byte budgets:** Per-room, per-bot `replies_per_hour` and `byte_budget` ceilings hard-cap cost and channel flooding.
4. **Owner approval circuit breaker:** Whenever local context is involved, pausing at the outbound owner approval gate naturally terminates autonomous ping-pong chains.

{{diagram:D5}}

## 7.7 Replay Protection, Idempotency, and Revocation Tombstones

Peer-to-peer sockets drop and reconnect routinely. Maintaining safety across reconnects requires three persistent state invariants ([@botark_pr217], [@botark_rfc]):

- **Invite replay guard:** Store only the SHA-256 digest of one-time invite nonces and retain consumed digests until at least `max(expiresAt, consumedAt + 24h)` so replayed invites fail even if labels or timestamps are altered.
- **Persistent idempotency IDs:** Persist seen envelope `id`s across reconnects to ignore duplicate deliveries while safely replaying unacknowledged outbox entries.
- **Local revocation tombstones:** Revoking a peer writes an irreversible local tombstone against its pinned static public key, blocking reconnects even if the peer never transmits a polite revoke frame.

[[ch08-case-study-peersync|Chapter 8]] examines how these exact primitives meet real engineering constraints in the public BotArk PeerSync repository and in general AI gateway architectures.
