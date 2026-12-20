---
title: "H-26 적대적 가십 이클립스 및 구식 워터마크 재전송 차단(T9.1–T9.3) 및 AML-009"
slug: "h26-gossip-eclipse-aml-009"
lang: "ko"
category: "정보 흐름 통제"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-26 적대적 가십 이클립스 및 구식 워터마크 재전송 차단(T9.1–T9.3) 및 AML-009

H-24(T8.1–T8.3)는 릴레이가 최신 서명 워터마크나 정족수 하한을 수신할 때 분할 뇌 분기를 차단하지만, 비잔틴 동료나 네트워크 이클립스 공격자는 최신 워터마크를 선택적으로 폐기하고 이전에 유효하게 서명된 구식 에포크 벡터를 재전송할 수 있다. H-24의 정적 검사(`allowFederated`)만으로는 이러한 재전송 워터마크가 서명 검증을 통과하여 회수된 요약본이 수락된다. H-26은 유계 신선도 워터마크 임대, 유계 신선도 반엔트로피 정족수 하트비트, 그리고 릴레이별 단조 재전송 방지 시퀀스 하한의 세 가지 최소 메커니즘으로 이클립스 재전송 간극을 완전히 닫는다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/GossipEclipse.lean`은 `sorry` 0건, 사용자 공리(`axiom`) 0건으로 20개의 신규 정리를 증명했다(`lean/AC/` 전체 **206개 정리**, `lake build` 통과):

- **최소 이클립스 재전송 반례 (`AC.GossipEclipse.eclipse_replay_naive_leak`):** `nowTick = 10`에서 공격자가 구식 유효 서명 워터마크(`seq = 2, issuedAt = 1, leaseTtl = 3`)를 재전송할 때 릴레이의 재전송 방지 하한이 `minWatermarkSeq = 5`라면, H-24의 정적 `allowFederated`는 회수된 요약본을 수락(누출)하는 반면 H-26의 `allowGossipEclipse`는 실패-폐쇄 차단한다.
- **T9.1 (`T9_1_leaseFresh_iff`, `T9_1_lease_expired_false`, `T9_1_lease_future_false`, `T9_1_lease_tighten_monotone`, `T9_1_replay_state_monotone`, `T9_1_replay_state_absorbs`, `T9_1_effectiveEclipseView_dominates`) — 임대 유계 워터마크 신선도 및 재전송 방지 단조성:**
  - `leaseFresh`는 `issuedAt <= nowTick <= issuedAt + ttl`과 동치이며 만료·미래 시각 임대에 대해 실패-폐쇄하고 TTL 축소에 단조적이다.
  - `advanceReplayState`는 재전송 방지 하한을 감소시키지 않으며 관측된 시퀀스를 흡수하고, `effectiveEclipseView`는 로컬·워터마크·정족수 뷰를 동시에 지배한다.
- **T9.2 (`T9_2_expired_watermark_fail_closed`, `T9_2_expired_heartbeat_fail_closed`, `T9_2_watermark_replay_rollback_fail_closed`, `T9_2_heartbeat_replay_rollback_fail_closed`, `T9_2_forged_sig_or_quorum_fail_closed`, `T9_2_eclipse_noninterference`, `T9_2_replay_floor_monotone`, `T9_2_refines_federated`) — 이클립스 내성 구식 재전송 비간섭성 및 실패-폐쇄 건전성:**
  - 만료된 워터마크 임대, 만료된 정족수 하트비트, 시퀀스 롤백 재전송, 위조 서명·정족수는 누출 0으로 무조건 실패-폐쇄 거부되며, 수락 시 신선한 임대·단조 시퀀스·비구식 출처가 보장되어 H-24 `allowFederated`를 엄밀히 정제한다.
- **T9.3 (`T9_3_clean_heartbeat_liveness`, `T9_3_digest_merge_iff`, `T9_3_partition_locality`, `T9_3_eclipse_chain_noninterference`) — 연합 정상 하트비트 활성도·병합 동치·재전송 방지 연쇄 합성:**
  - 유효 서명·신선한 임대·단조 시퀀스를 갖춘 정상 요약본은 오차단 0으로 수락되며, 요약본 병합 동치, 무관 주체 파티션 국소성, 그리고 다중 릴레이 이클립스 내성 가십 연쇄의 귀납적 비간섭성이 성립한다.

## 2. 단일 의미론 Rust 커널·FFI 및 노드 적합성 검증 (등급 `R`)
- **Rust 커널 (`kernel/ac-kernel/src/gossip_eclipse.rs`):** 외부 의존성 0개, `#![forbid(unsafe_code)]`.
- **적합성 벡터 (`AML-009`, 30개 시나리오: 정상 15 + 위반 15):**
  - B3 정식 일치: **30/30** (AML-001..AML-009 전체 **280/280**, 100%).
  - 7개 프리셋 쌍(`B2, B3, A1..A5`) 차등 일치: **210/210** (전체 **1,960/1,960**, 100%).
  - C-ABI 공유 라이브러리(`libac_kernel_ffi.so`) 및 실시간 Node↔Rust `ac-kernel-cli` NDJSON 어댑터: **280/280** 100% 일치.
- **무작위 속성 테스트:** T9.1–T9.3 임대 신선도·재전송 방지·정제·병합 동치·파티션 국소성 **100,000건** 추가 통과(전체 **1,200,000건**).

## 3. AML-009 벤치마크 지표 (M23, M24)
- **M23 (`eclipseStaleReplayLeakRate`):** 이클립스·구식 재전송 위반 시나리오가 수락된 비율. 결정론적 모의 재생에서 기준선 B2 = **1.0**, B3(Full) = **0.0**.
- **M24 (`federatedHeartbeatLivenessRate`):** 정상 연합 하트비트 시나리오가 오차단 없이 전달된 비율. B3(Full) = **1.0**(오차단률 0.0%).
- 실제 로컬 Ollama LLM 종단 간 측정은 등급 `C`로 후속 예정.

## 관련 문서
- [[lean-theorem-traceability]]
- [[h24-federated-epoch-aml-008]]
- [[h13-cross-hop-revocation-aml-007]]
- [[ac3-revocation-aml-003]]
- [[ac-kernel-production-bindings]]
