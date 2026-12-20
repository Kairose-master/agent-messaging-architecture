---
title: "7장. 전송과 신원: 암호학적 귀속과 루프 방지"
slug: "ch07-transport-and-identity"
lang: "ko"
order: 7
diagrams: ["D5"]
---

# 7장. 전송과 신원: 암호학적 귀속과 루프 방지

정보 흐름 경계가 아무리 정교해도, 전송 계층에서 신원을 위조할 수 있으면 모든 정책은 무너진다. 다중 주체 에이전틱 메시징에서 "Alice의 봇이 말했다"는 표현은 UI 표시 이름(`"Alice's Bot"`)이 아니라 **암호학적으로 검증 가능한 키 결합과 서명 체인**을 뜻해야 한다. 동시에, 사람이 아니라 자율 에이전트가 메시지를 수신하고 응답하는 환경에서는 **[[bot-loop-prevention|봇 간 핑퐁 루프 방지]]**가 애플리케이션 팁이 아니라 프로토콜 수준의 종료 조건으로 들어가야 한다.

이 장은 [[noise-xx|Noise 프로토콜]], [[double-ratchet|Double Ratchet]]과 [[mls|MLS]], [[didcomm|DIDComm]]과 [[anp|ANP]], 그리고 [[mcp|MCP]]·[[a2a|A2A]]의 설계 지형을 비교한 뒤, [[owner-signed-roster|소유자 서명 로스터]], [[bot-cert|BotCert]], 루프 방지 상태머신, 재전송 방지를 다룬다.

## 7.1 Noise 프레임워크와 XX 패턴

Trevor Perrin이 설계한 **Noise Protocol Framework**([@perrin2018], Revision 34)는 Diffie-Hellman(DH) 키 합의에 기반한 현대적 암호화 핸드셰이크 프레임워크다. TLS처럼 무거운 인증 기관(CA) 계층을 강제하지 않으면서도 상호 인증, 전방향 비밀성(forward secrecy), 신원 은닉(identity hiding)을 간결한 상태머신으로 제공한다.

특히 **[[noise-xx|Noise XX]]** 패턴(`Noise_XX_25519_AESGCM_SHA256` 등)은 두 피어가 사전에 상대방의 정적 공개키를 알지 못하는 상태에서도 3개의 메시지로 상호 인증과 전송 키 분리를 완료한다:

```text
-> e
<- e, ee, s, es
-> s, se
```

- 첫 메시지에서 개시자(initiator)가 임시 키 `e`를 보낸다.
- 두 번째 메시지에서 응답자(responder)가 자신의 임시 키 `e`와 암호화된 정적 키 `s`를 보내며 `ee`, `es` DH를 혼합한다.
- 세 번째 메시지에서 개시자가 자신의 암호화된 정적 키 `s`를 보내며 `se` DH를 완료하고, 이후 `split()`으로 송수신 전용 `CipherState` 쌍을 얻는다.

반면 QR 코드나 초대 링크처럼 응답자의 정적 공개키를 사전에 아는 페어링 흐름에서는 `Noise_IK` 또는 사전 공유 초대 비밀을 결합한 `Noise_IKpsk2`가 1-RTT 인증을 제공한다([@perrin2018], [@botark_rfc]). 어떤 패턴을 쓰든 핵심은 **최초 페어링 이후 상대방의 정적 공개키를 불변으로 고정(pinning)**하고, 세션 종료 시 임시·정적 스칼라와 체이닝 키를 메모리에서 제로화(`destroy()`)하며, AEAD nonce 상한 도달 전에 강제 재핸드셰이크를 수행하는 것이다([@botark_pr212], [@botark_pr214]).

## 7.2 종단 간 메시징의 계보: Double Ratchet과 MLS

에이전트 메시징의 암호화 요구사항은 인간용 종단 간 암호화(E2EE) 메신저가 수십 년간 다듬어 온 프로토콜과 깊이 맞닿아 있다.

- **[[double-ratchet|Double Ratchet]] ([@perrin2025]):** Signal 사양(Revision 4)으로 정리된 Double Ratchet은 대칭키 KDF 래칫과 DH 래칫을 결합해, 1:1 비동기 메시징에서 전방향 비밀성(FS)과 침해 후 보안(PCS, post-compromise security)을 제공한다.
- **[[mls|MLS (Messaging Layer Security)]] ([@barnes2023], RFC 9420):** IETF 표준 트랙으로 제정된 MLS는 대규모 그룹 메시징에서 $O(\log n)$ 비용으로 그룹 키 합의, 멤버 추가·제거, 에포크(epoch) 기반 상태 전이를 처리한다.

소규모 피어 방(예: 참가자 16명 이하)에서는 1:1 Noise 세션 위에서 쌍별 팬아웃(pairwise fan-out)을 수행하는 편이 구현 복잡도와 감사 용이성 면에서 유리하다([@botark_rfc]). 그러나 수십~수백 명의 소유자와 에이전트가 참여하는 조직 단위 방으로 확장될 때는 MLS의 TreeKEM 기반 그룹 키 관리가 자연스러운 진화 경로가 된다.

## 7.3 분산 신원: DIDComm과 ANP

중앙 신원 제공자(IdP) 없이 조직 간 에이전트 신원을 교환하려는 흐름에서는 분산 신원(DID) 기반 규격이 주목받는다.

- **[[didcomm|DIDComm Messaging]] ([@didcomm], v2.1):** Decentralized Identity Foundation(DIF)의 비준 사양으로, 전송 프로토콜에 독립적인 암호화 봉투(JWM/JWE 기반)와 라우팅·중계 메커니즘을 정의한다.
- **[[anp|Agent Network Protocol (ANP)]] ([@anp], v1.2):** DID:WBA(Web-Based Agent) 방식의 신원·발견·메시징 프로파일을 제시하며, 종단 간 암호화 1:1 및 그룹 메시징 프로파일을 포함한다.

## 7.4 에이전트 상호운용 프로토콜: MCP와 A2A의 경계

오늘날 실무에서 가장 널리 쓰이는 두 에이전트 표준은 **[[mcp|MCP (Model Context Protocol)]]**([@mcp], 2026-07-28 사양)와 **[[a2a|A2A (Agent2Agent Protocol)]]**([@a2a], 1.0.0 사양)다. Ehtesham 등([@ehtesham2025])은 MCP, ACP, A2A, ANP의 역할 분담을 비교 정리했다.

| 프로토콜 | 주된 층위 | 강점 | 다중 주체 메시징에서의 공백 |
|---|---|---|---|
| **[[fipa-acl-kqml|KQML / FIPA ACL]]** ([@finin1994], [@fipa2002]) | 언어행위 의미론 | 수행어 기반 의도 형식화 | 암호학적 신원·IFC·런타임 격리 부재 |
| **[[mcp|MCP]]** ([@mcp]) | 에이전트 ↔ 도구/리소스 | 로컬·원격 도구 호출 표준화 | 다중 소유자 방·교차 신원 IFC 미정의 |
| **[[a2a|A2A]]** ([@a2a]) | 에이전트 ↔ 에이전트 태스크 | Agent Card 발견, 비동기 태스크·스트리밍 | 종단 간 E2EE·로컬 기밀 해제·세션 격리는 구현자 몫 |
| **[[didcomm|DIDComm]] / [[anp|ANP]]** ([@didcomm], [@anp]) | 분산 신원·메시징 | 중앙 IdP 없는 신원·E2EE 봉투 | LLM 런타임 IFC·소유자 승인 게이트는 상위 계층 과제 |
| **Noise / MLS 기반 PeerSync** ([@perrin2018], [@barnes2023], [@botark_rfc]) | 피어 간 E2EE 전송·방 | 정적 키 고정, 로컬 실행, 소유자 서명 귀속 | 대규모 연합 발견(discovery)은 별도 계층 필요 |

핵심은 명확하다. **MCP는 에이전트의 손발(도구 연결), A2A는 태스크 위임 인터페이스, 그리고 에이전틱 메시징은 서로 다른 소유자 간 신뢰 경계를 넘는 E2EE 통신·귀속·정보 흐름 계층**이다. 서로 대체 관계가 아니라 직교하는 계층이다.

## 7.5 소유자 서명 로스터와 봇 인증서 (설계)

다중 소유자 방에서 중계자나 방 관리자가 메시지를 전달할 때, 전송 계층(Noise)이 인증하는 것은 **직전 홉(hop)**이지 원 작성자(author)가 아니다. 따라서 애플리케이션 프레임 수준의 **[[cryptographic-attribution|암호학적 신원 귀속]]**이 필요하다.

[[botark-peersync|BotArk PeerSync]] RFC([@botark_rfc])는 이를 위해 두 가지 **설계** 프리미티브를 정의한다(조회 시점 기준 코드 미구현, 설계 단계):

1. **[[owner-signed-roster|소유자 서명 로스터 (RoomRoster)]]:** 방 관리자가 Ed25519 키로 서명한 에포크(`epoch`) 기반 멤버·봇 명단. 각 에포크는 이전 해시(`prevHash`)를 연결해 체인을 이루며, 같은 에포크에 서로 다른 두 로스터가 관측되면 **이중 제시(equivocation)**로 탐지해 첫 로스터를 유지하고 충돌을 표시한다.
2. **[[bot-cert|봇 인증서 (BotCert)]]:** 봇에 별도 장기 키를 주지 않고, 소유자의 Ed25519 키가 `{ roomId, botRef, scopes: ["room.reply"], exp }`(만료 30일 이하)에 서명한다. 봇이 방에 보내는 모든 응답 프레임 역시 소유자 키의 서명을 담고, 인증서 철회(recall)는 다음 로스터 에포크에 반영된다.

이 설계의 장점은 **키 관리 표면의 최소화**다. 봇은 플랫폼 로그인이나 로컬 어댑터로 실행되지만, 외부 피어에게는 오직 소유자의 암호학적 신원에 종속된 위임체로만 보인다. 또한 X25519(Noise 정적 키)와 Ed25519(로스터·인증서·응답 서명)는 동일한 시드에서 도메인 분리 HKDF로 유도해 원시 스칼라 재사용을 막는다([@botark_rfc]).

## 7.6 봇 간 핑퐁 루프 방지 (설계)

자율 봇 두 대가 같은 방에 들어오면, A의 봇이 B의 봇을 언급하거나 응답하고 B의 봇이 다시 응답하는 **무한 핑퐁 루프**가 쉽게 발생한다. 이를 프롬프트로("서로 두 번 이상 답하지 마") 막는 것은 신뢰할 수 없다.

프로토콜과 런타임 수준에서는 다음 네 가지 **결정론적 가드레일**을 결합해야 한다([@botark_rfc], 설계 단계):

1. **원격 비기동 기본값:** 원격 피어 메시지는 기본적으로 로컬 봇 실행을 자동 시작하지 않는다(기본 호출자는 소유자).
2. **홉 카운트(hop count) 상한:** 봇 응답 체인의 `hop` 필드를 매 봇 발화마다 1씩 증가시키고, 상한(예: `max_hops`)에 도달하면 런타임이 호출을 거부한다.
3. **시간당 응답 수 및 바이트 예산:** 방별·봇별 `replies_per_hour`와 `byte_budget`을 강제해, 정상 호출이더라도 폭주 비용을 하드 캡으로 묶는다.
4. **명시적 소유자 승인 연계:** 예산 내에서도 로컬 맥락이 관여하면 소유자 승인 대기 상태로 진입시켜 자율 연쇄를 끊는다.

{{diagram:D5}}

## 7.7 재전송·재생 공격과 Idempotency

분산 피어 통신에서는 소켓 단절과 재연결이 일상이다. 재전송을 안전하게 처리하면서도 재생 공격(replay attack)을 막으려면 세 가지 상태 불변식이 필요하다([@botark_pr217], [@botark_rfc]):

- **초대 재생 방지:** 일회용 초대 토큰은 원문 대신 SHA-256 해시만 저장하고, 사용된 nonce 해시를 만료 시점 이후 일정 기간(예: `max(expiresAt, consumedAt + 24h)`) 유지해 재사용을 차단한다.
- **영속 Idempotency ID:** 메시지 `id`와 이미 수신한 `seen_ids`를 재연결을 넘어 디스크에 영속화해, 중복 전달은 무시하되 유실된 outbox 프레임은 안전하게 재전송한다.
- **폐기 묘비(revocation tombstone):** 한 번 폐기(revoke)한 피어의 정적 공개키는 로컬 tombstone으로 남겨, 상대가 `pair.revoke`를 보내지 않거나 다시 접속을 시도해도 영구 거부한다.

다음 [[ch08-case-study-peersync|8장]]에서는 지금까지 다룬 이론과 프로토콜이 실제 오픈소스 프로젝트(BotArk PeerSync)와 범용 AI 게이트웨이 패턴에서 어떻게 부딪히고 구현되는지를 사실 그대로 추적한다.
