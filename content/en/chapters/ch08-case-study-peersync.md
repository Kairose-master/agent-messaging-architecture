---
title: "Chapter 8. Case Study: BotArk PeerSync and General AI Gateway Patterns"
slug: "ch08-case-study-peersync"
lang: "en"
order: 8
diagrams: ["D6"]
---

# Chapter 8. Case Study: BotArk PeerSync and General AI Gateway Patterns

Security theory is tested when it collides with code review and product constraints. This chapter traces how the principles developed in Chapters 1–7—information-flow boundaries, isolated sessions, cryptographic attribution, and explicit declassification—took concrete shape in the public design threads and pull requests of **[[botark-peersync|BotArk PeerSync]]**, alongside reproducible gateway patterns generalized beyond any single codebase.

All BotArk facts below are verified directly against the public MIT-licensed repository `qybaihe/botark` as of December 20, 2026 (KST), with an explicit separation between **merged code**, **open PRs under review**, and **RFC-only design items**.

## 8.1 Background: Cross-Account Proposal (#175) and RFC (#180)

BotArk is a local-first desktop workspace that lets a single user manage multiple personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark, Hermes, and others). It already shipped a `mobileSync` bridge for pairing a user's phone, but `mobileSync` assumes a **same-user** trust boundary and can sync credentials and workspace snapshots.

Issue #175 ([@botark_i175]) proposed extending BotArk to **account-to-account messaging** across distinct owners and machines under a strict invariant: *platform logins and credentials never leave the machine that owns them.* The merged RFC in PR #180 ([@botark_pr180], `docs/peer-sync/README.md`, [@botark_rfc]) enforced complete isolation from `mobileSync` (separate module, IPC namespace, vault keys, and storage directory) and staged delivery across small PRs: 2a-i → 2a-ii → 2b → 3a → 3b → 4.

## 8.2 Confidentiality in Multi-Owner Rooms (#195) and Maintainer Guidance

Issue #195 ([@botark_i195]) marks the conceptual turning point echoed throughout this book. Proposing a WeChat-style shared room where multiple humans and their locally hosted bots collaborate in one view, the author asked maintainers to weigh four confidentiality models: per-room scopes, read/write taint separation, owner approval gates, and [[bell-lapadula|BLP]]-style No Write Down.

Maintainer `qybaihe`'s response crystallized the practical boundary between formal IFC and LLM engineering ([@botark_i195]):

> Recommend **default-deny + isolated sessions + explicit outbound owner gates** rather than trying to enforce Bell–LaPadula labels on free-form LLM text.

Three concrete decisions followed:

1. **Context-free isolated sessions by default:** A bot executing in a peer room starts in a fresh session with no local memory, no prior private chats, no local files or MCP tools, and no workspace portal. A dedicated peer-room runner treats all inbound peer text as untrusted quoted data and escapes line-leading `[TOOL]`, `[HANDOFF]`, and `[FINAL]` markers.
2. **One-way structural taint:** Remote content never becomes trusted local input, enforced via a branded tainted type at the main-process ingest boundary rather than an advisory JSON flag.
3. **Outbound owner approval gate:** Because LLMs cannot reliably self-classify whether a generated sentence leaks private context, initial cross-account bot replies require owner approval before posting; any future opt-in local context scope must explicitly surface every attached source to the owner prior to send.

This engineering consensus aligns directly with the BLP limitations in [[ch05-ifc-for-llm-agents|Chapter 5]] and the [[declassification|declassification]] ([@sabelfeld2009]) and [[fides|IFC]] ([@costa2025]) models in [[ch06-declassification-and-causal-logs|Chapter 6]].

## 8.3 Cryptographic Foundation: Noise XX Move (#212) and Hardening (#214) — [Merged]

Following the agreed small-PR sequence, two merged pull requests established the cryptographic base:

- **PR #212 (PR 2a-i, merged 2026-12-20, [@botark_pr212]):** Pure mechanical move of Muse's existing `Noise_XX_25519_AESGCM_SHA256` implementation into `src/main/crypto/noise/` with zero behavior change, pinning byte-identical empty-prologue test vectors verified against an independent from-spec computation ([@perrin2018]).
- **PR #214 (PR 2a-ii crypto hardening, merged 2026-12-20, [@botark_pr214]):** Added three hardening primitives to the shared Noise XX module:
  1. **Persistent static-key injection and `NoiseXXResponder`:** Validates 32-byte X25519 key material and public/private match, copying injected scalars so handshake `destroy()` never mutates a caller's long-lived vault key.
  2. **Idempotent `destroy()` key zeroization:** Zero-fills static/ephemeral scalars, chaining key, DH shared secrets, HKDF temporaries, and cipher keys; `split()` returns independent transport cipher copies; post-destroy calls fail closed.
  3. **Nonce ceiling and re-handshake signaling:** Enforces a hard ceiling of `2^32` on `CipherState` with default `rehandshakeAt = 2^32 - 2^16`, throwing without incrementing at the hard limit to prevent AEAD nonce reuse.

## 8.4 Local Identity, Invite Pairing, and Pinned Peer Store (#217) — [Open, Under Review]

PR #217 ([@botark_pr217], **open and unmerged** as of December 20, 2026) adds the self-contained identity and pairing layer under `src/main/peersync/` with no sockets or UI:

- **Local identity and fail-closed storage:** Defines deterministic `peerId = base64url(SHA-256("botark-peer-v1" || 0x00 || staticPublicKey))`. Secret persistence uses an injected OS-keychain secret box (`safeStorage`), failing closed on plaintext echo, Linux `basic_text`, or missing keychains, written atomically with mode `0600`. Corrupt files throw without overwriting or minting replacement keys.
- **Invite URI and replay guard:** Uses `botark://peer-invite?v=1&pk&nonce&iat&exp[&label][&ep]` (lifetime 1 s–10 m, +60 s clock skew). Rejects non-canonical public keys (high bit set), all-zero and all 7 low-order Curve25519 points, and control/bidi characters; restricts endpoints to private RFC1918, link-local, Tailscale `100.64/10`, IPv6 ULA, `*.local`, and `*.ts.net` (rejecting loopback and public IPs). `InviteReplayGuard` stores SHA-256 digests of 16-byte nonces to block replay.
- **Pinned peer store:** Pins immutable `staticPublicKey` per `peerId`, rejecting key-pinning conflicts and silent re-pairing of revoked peers.

## 8.5 RFC Design-Stage Components — [Not Yet Implemented]

At the time of verification, the following components exist **solely as RFC design specifications** ([@botark_rfc], [@botark_i195]), not merged runtime code:

| Component | Target Phase | Design Summary |
|---|---|---|
| Handshake pattern alignment | PR 2b (design) | RFC specifies `Noise_IKpsk2` binding invite secret as PSK, whereas merged #212/#214 build on `Noise_XX`—to be reconciled during transport work |
| Direct LAN/Tailscale DM | PR 2b (design) | `maxPayload: 65536`, binary frames only, lexicographically smaller `peerId` tie-break, persistent idempotency `id`, local tombstones |
| [[owner-signed-roster|RoomRoster]] | PR 3a (design) | Admin Ed25519 signature, `epoch` + `prevHash`, max 16 participants (incl. bots), equivocation detection |
| [[bot-cert|BotCert]] & author signatures | PR 3b (design) | No bot keys; owner Ed25519 signs cert (`room.reply`, $\le 30$ days) and every bot reply |
| [[bot-loop-prevention|Bot loop prevention]] | PR 3b (design) | No remote auto-summon by default + hop count + replies per hour + byte budget |
| Isolated peer runner + approval gate | PR 3b (design) | `freshRoomSession`, structural taint boundary, outbound owner approval gate |

{{diagram:D6}}

## 8.6 Reproducible Patterns for General AI Gateways

Even outside desktop peer rooms, general-purpose AI messaging gateways converge on the same three architectural patterns (mapped module-by-module to public code and tests in [[universal-ai-gateway|Universal AI Gateway (Case Study)]] and [@universal_ai_gateway]):

1. **[[read-write-session-separation|Read/write session separation]]:** Separate untrusted inbound ingestion, privileged local context retrieval, and outbound dispatch into distinct execution contexts with non-overlapping tool capabilities.
2. **[[t2-approval-gate|T2 approval gates]]:** Funnel every irreversible external send, cross-principal message, or state mutation through a single approval queue that pins the exact outbound payload and source list by hash.
3. **[[causal-log|Auditable causal logs]]:** Persist an append-only provenance DAG linking inbound messages, local context reads, model generations, owner approvals, and signed wire frames so any post-incident audit can replay the exact causal chain.

## 8.7 Lessons from the Gap Between Design and Code

Three practical engineering lessons stand out from PeerSync's staged rollout:

- **Pragmatic boundaries beat idealized labels:** Replacing sentence-level BLP aspirations with "context-free isolated sessions + outbound owner gates" eliminates the dominant leakage paths deterministically.
- **Layered cryptographic verification:** Splitting work into mechanical move (#212) → key injection/zeroization/nonce limits (#214) → identity/invite/pinning (#217) makes every security invariant testable against independent spec vectors.
- **Track design–code deltas explicitly:** Documenting where the RFC specifies `IKpsk2` while the first shared crypto module ships `XX` prevents silent architectural drift.

[[ch09-principles-and-open-problems|Chapter 9]] distills the entire monograph into ten engineering principles and maps the open research problems that remain unsolved.


## 8.8 Companion Workbench: Agent Message Lab

**Agent Message Lab** ([@messagelab]) is a public local workbench built on BotArk room code. It reuses BotArk's room parser, mentions, tool-request classification, and isolated-context generation, and runs PeerSync identity, invite, invite-replay guard, and peer-store code inside one process. It needs no accounts, API keys, external LLMs, or outbound sends; peers, approvals, and receipts are simulated, and the local Ed25519 approvals cover only fixed notices from one synthetic owner. It offers six scenarios across 17 settings: joint observation (shared, separated, or pre-assigned ledgers), a third message (joint vs. pairwise checks), summaries and labels (input join vs. summarizer inheritance), agent handoff (automatic, via administrator, or manual), approval reuse (replay, recipient, body, expiry, roster), and delayed delivery confirmation (keeping vs. immediately releasing the observation reservation).

These scenarios exercise the same design questions as this chapter—room classification, handoff markers, invite replay, and peer revocation—together with the joint-observation questions of [[ch06-declassification-and-causal-logs|Chapter 6]] §6.8. The lab states its limits explicitly: real human consent, remote peer exchange, production authorization enforcement, distributed ledgers, and remote MCP connections are out of scope.
