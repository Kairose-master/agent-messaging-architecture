---
title: "범용 AI 게이트웨이 (사례 연구)"
slug: "universal-ai-gateway"
lang: "ko"
category: "Case Study"
chapters: ["ch05-ifc-for-llm-agents","ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# 범용 AI 게이트웨이 (사례 연구)

> **정의:** 공개 저장소 `Kairose-master/universal-ai-gateway` (MIT)는 비서형 AI의 기억·도구·결제·메시지 호출을 단일 집행 경계에서 통제하는 참조 구현으로, 이 책의 BLP/Biba 라벨·오염 추적·읽기/쓰기 세션 분리·T2 승인 게이트·일회용 능력 토큰을 코드와 테스트로 검증한다([@universal_ai_gateway]).

## 이 책에서의 역할

[[ch08-case-study-peersync|8장]] §8.6이 개념 수준으로 정리한 범용 AI 게이트웨이 패턴을 실제 코드와 테스트에 대응시키는 사례 연구다. 저장소 쪽의 양방향 대조 문서는 `docs/agent-messaging-link.md`에 있다. [[botark-peersync|BotArk PeerSync]]가 다중 소유자 피어 전송·방 격리 쪽에서 출발한다면, `universal-ai-gateway`는 한 소유자(및 로컬 3인 시연)의 도구 실행 경계에서 정보 흐름과 승인을 강제하는 쪽에서 출발한다.

## 개념–구현–테스트 대조표

| 이 책의 개념 | `universal-ai-gateway`의 동작 | 파일·심볼 | 확인 테스트 | 상태 |
|---|---|---|---|---|
| [[bell-lapadula]] · [[star-property]] · [[lattice-model]] | 3단계 기밀 격자(`L1_TEAM < L2_ACQUAINTANCE < L3_PRIVATE`, 실행 기본 `L1_TEAM`·`L3_PRIVATE`) 위에서 `join_labels`로 상한을 계산하고 `NO_READ_UP`·`NO_WRITE_DOWN`을 거부한다. | `gateway/gateway/types.py` (`ConfLevel`), `gateway/gateway/labels.py` (`Label`, `join_labels`, `flows_to`, `read_reason`, `write_reason`) | `gateway/tests/test_s14_blp_properties.py`, `test_s1_properties.py`, `test_s2_properties.py` | 구현됨 |
| [[biba]] · [[provenance]] | `Provenance.EXTERNAL` 입력은 자동으로 `IntegLevel.LOW`로 강등되고, 제자리 덮어쓰기(`NO_WRITE_UP`)와 저무결성 고위험 호출(`LOW_INTEGRITY_T2`, `LOW_INTEGRITY_CONTROL`)을 차단한다. | `gateway/gateway/labels.py` (`Label.__post_init__`, `write_reason`), `gateway/gateway/policy.py` (`evaluate`), `gateway/gateway/enforce.py` (`_raise_external_taint`) | `gateway/tests/test_s2_properties.py`, `test_s3_properties.py`, `test_s14_blp_properties.py` | 구현됨 |
| [[taint-tracking]] | 행위자·세션별 `Taint` 객체가 읽은 라벨의 기밀 상한과 무결성 하한을 누적하고, 외부 쓰기와 메시지 송신 전에 검사한다. | `gateway/gateway/labels.py` (`Taint`), `gateway/gateway/enforce.py` (`Gateway.taint`, `session_taint`, `actor_taint`), `mesh/gateway_node.py` (`taint_report`) | `gateway/tests/test_s1_properties.py`, `test_s2_properties.py`, `live/test_c4_session_split.py` | 구현됨 |
| [[read-write-session-separation]] | `LiveGateway._session_of`가 서명된 노드의 `session`(`read`/`write`)별로 오염을 분리하고, 쓰기 세션 T2 보류 시 읽기 세션 무결성을 caveat으로 남긴다. (기본 데모 `Gateway`는 단일 세션이다.) | `gateway/gateway/live.py` (`LiveGateway._session_of`), `gateway/gateway/enforce.py` (`Gateway.session_taint`) | `gateway/tests/live/test_c4_session_split.py`, `live/test_c4_owner_review_session.py` | 구현됨 |
| [[declassification]] | 결정론적 규칙(`busyfree-bits.v1`)으로 가용 시간 비트만 추출하거나, `HELD_PENDING_DECLASSIFICATION` 보류 후 소유자 Ed25519 서명으로 기밀 해제를 허가한다. | `gateway/gateway/policy.py` (`BUSYFREE_RULE`, `busyfree_bits`, `declassification_reason`), `mesh/gateway_node.py` (`GatewayNode.declassify`) | `gateway/tests/test_s1_properties.py`, `test_c11_leak_bits.py`, `mesh/tests/test_flow.py` | 구현됨 |
| [[t2-approval-gate]] · [[owner-approval-gate]] | 고위험 도구 호출은 `PENDING_OWNER_APPROVAL`로 보류되고, `action_hash`와 Ed25519 소유자 서명·만료·보류 상한·속도 제한을 통과해야 실행된다. | `gateway/gateway/approval.py` (`action_hash`, `verify_approval`, `PendingStore`, `ApprovalService`), `gateway/gateway/enforce.py` (`Gateway.grant`), `gateway/gateway/owner_keys.py` | `gateway/tests/test_approval.py`, `test_s3_properties.py`, `live/test_c8_owner_keys.py` | 구현됨 |
| [[camel|능력 제어]]와 서명된 계획 IR | 일회용 `Capability`(`uses=1`, 만료·리소스·금액·해시 caveat)와 서명된 `PlanIR` 전이 기계, Cedar·`policy.py` 이중 평가(`POLICY_MISMATCH`), 오케스트레이터 실행 금지(`ORCHESTRATOR_NO_EXEC`)를 집행한다. | `gateway/gateway/approval.py` (`Capability`, `CapabilityStore`), `gateway/gateway/plan_ir.py` (`PlanIR`), `gateway/gateway/cedar_runtime.py` (`authorize`), `gateway/gateway/orchestrator.py` | `gateway/tests/test_approval.py`, `test_cedar_properties.py`, `test_c1_properties.py`, `live/test_c16_orchestrator.py` | 구현됨 |
| [[confinement-problem]] · [[indirect-prompt-injection]] | 직접 브라우저·HTTP 접근(`NO_DIRECT_BROWSER`, `NO_DIRECT_HTTP`)을 차단하고, 커넥터 허용 목록·외부 MCP 정의 해시 고정(`EXTERNAL_MCP_DEFINITION_CHANGED`)·메모리 격리(`quarantine_and_revoke`)를 둔다. | `gateway/gateway/types.py` (`direct_access_reason`), `gateway/gateway/connectors.py`, `gateway/gateway/external_mcp.py`, `gateway/gateway/enforce.py` (`quarantine_and_revoke`) | `gateway/tests/test_s2_properties.py`, `test_mcp_properties.py`, `test_host_check.py` | 구현됨 |
| 결제 결속 (x402 + T2 승인) | 테스트넷·모의 네트워크만 허용하고 메인넷을 거부하며, T2 승인의 금액·수취인·네트워크 해시(`approval_terms_hash`)를 x402 결제 논스에 결속한다. | `gateway/gateway/x402_binding.py` (`network_decision`, `approval_terms_hash`, `payment_nonce`, `X402Session`) | `gateway/tests/test_x402_binding.py`, `test_scenario_b3.py`, `x402/test_properties.py` | 구현됨 |
| [[causal-log]] | 선형 SHA-256 해시 체인(`audit_root`), 비밀 키 금지(`FORBIDDEN_KEYS`), 기록 실패 시 fail-closed, mesh의 send↔ack 1-hop `peer_record_hash`는 있으나 다중 부모 컨텍스트 윈도우 DAG는 없다. | `gateway/gateway/audit.py` (`AuditLog`, `chain_hash`, `verify_chain`), `gateway/gateway/audit_file.py`, `mesh/gateway_node.py` (`message_ack`) | `gateway/tests/live/test_audit_persist.py`, `mesh/tests/test_message_props.py` | 다르게 구현 |
| [[agentic-messaging]] · 재전송 방지 | 단일 mesh 게이트웨이 노드(`:9100`)가 서명된 `mesh.message.send`·`ack`를 검증하고 `used_intents`로 재생을 거부(`409 replay`)하며 송신측 No Write Down을 검사한다. 수신측 자동 오염 전파와 분산 피어 교환은 없다. | `mesh/messaging.py` (`valid_message_intent`, `new_message`), `mesh/gateway_node.py` (`message_send`, `message_inbox`, `message_ack`) | `mesh/tests/test_message_props.py`, `mesh/tests/test_scenario_m10.py` | 일부 |
| [[noise-xx]] · [[double-ratchet]] · [[mls]] | 로컬 HTTP, 정적 연결 토큰, 페이로드 Ed25519 서명만 사용한다. E2EE 전송 계층은 없다. | — | — | 없음 |
| [[owner-signed-roster]] · [[bot-cert]] · [[peer-room-isolation]] · [[bot-loop-prevention]] | 고정 3인 소유자(`owner-A/B/C`)와 정적 토폴로지 키 표를 쓴다. 동적 로스터·봇 인증서·무맥락 피어 방 격리·봇 루프 방지 상태머신은 없다. | — | — | 없음 |
| [[decentralized-label-model]] · 공동 관찰 · 교차 홉 취소 | 공용 노드의 원저자 철회(`mesh/shared_node.py`)는 있으나, 결합 노출을 추적하는 공동 관찰 원장이나 분산 피어 간 다중 홉 취소 전파는 없다. | `mesh/shared_node.py` (`SharedNode`, `REVOKE_TOOL`) | `mesh/tests/test_shared_commit.py` | 없음 |

총 14개 개념 가운데 **9개 구현됨**, **1개 일부**, **1개 다르게 구현**, **3개 없음**이다.

## 다중 주체 메시징 모델과의 핵심 격차

1. **암호학적 전송과 동적 신원 부재:** 로컬 HTTP와 정적 토큰·토폴로지 키만으로는 서로 다른 계정의 피어가 동적으로 합류·회수되는 환경([[ch07-transport-and-identity|7장]])을 감당할 수 없다.
2. **선형 감사 체인과 다중 부모 인과 로그의 차이:** `AuditLog`는 순차 해시 체인이라, 어떤 외부 답장이 어떤 수신 메시지와 로컬 기억 읽기에 의존했는지 리플레이하는 [[causal-log|인과 로그 DAG]]를 직접 표현하지 못한다.
3. **방 격리·루프 방지·공동 관찰 부재:** 다중 소유자 대화방의 [[peer-room-isolation|기본값 무맥락 격리]], [[bot-loop-prevention|핑퐁 루프 방지]], 그리고 여러 메시지의 결합 노출을 막는 공동 관찰 공개 계획([[ch06-declassification-and-causal-logs|6장]] §6.8)은 구현 범위 밖이다.

## [설계 제안 · 미구현] 수신 에이전트 메시지의 게이트웨이 통과 경로

> 아래 경로는 향후 두 아키텍처를 결합하기 위한 **설계 제안**이며, 현재 `universal-ai-gateway`에 구현되어 있지 않다.

외부 피어에서 들어온 에이전트 메시지를 게이트웨이로 통과시킬 때는 **발신자 신원·전송 검증**(Noise XX 정적 키 + 소유자 서명 로스터/BotCert + 홉 한도) → **초기 라벨 부여**(`ConfLevel` + `IntegLevel.LOW` + `Provenance.EXTERNAL`) → **읽기 세션 오염 전파**(쓰기 세션과 격리) → **이중 정책 판정**(Cedar + `policy.py`) → **T2 소유자 승인 및 일회용 Capability 발급**(외부 답장·결제·하향 쓰기 시) → **인과 로그 DAG 영수증 환류**(`parents[]` 배열로 수신·판정·승인·전송 해시 연결) 순서를 따른다. 이 가운데 라벨 강등, `LiveGateway`의 읽기/쓰기 세션 분리, Cedar+policy 이중 판정, Ed25519 T2 승인과 1회용 Capability, 그리고 mesh의 서명된 Intent·재생 방지는 이미 존재하며, Noise XX/로스터/루프 어댑터, `message_inbox` 수신 시 자동 `read` taint 갱신 훅, `AuditLog`의 다중 부모 `parents[]` 스키마를 새로 붙여야 한다.

## 관련 장
- [[ch05-ifc-for-llm-agents]]
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]
- [[ch09-principles-and-open-problems]]

## 관련 위키 문서
- [[botark-peersync]]
- [[t2-approval-gate]]
- [[read-write-session-separation]]
- [[declassification]]
- [[causal-log]]
- [[confinement-problem]]

## 출처
[@universal_ai_gateway]
