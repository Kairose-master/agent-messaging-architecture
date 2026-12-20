---
title: "H-24 연합 릴레이 간 비잔틴·분할 뇌 에포크 테이블 분기(T8.1–T8.3) 및 AML-008"
slug: "h24-federated-epoch-aml-008"
lang: "ko"
category: "정보 흐름 통제"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-24 연합 릴레이 간 비잔틴·분할 뇌 에포크 테이블 분기(T8.1–T8.3) 및 AML-008

다중 홉 릴레이가 전역 동기 잠금(global synchronous locking) 없이 연합(federation)되어 비동기적으로 운영될 때, 네트워크 파티션이나 가십 지연으로 인해 한 릴레이($R_2$)가 구식 로컬 에포크 테이블을 보유한 채 다른 릴레이($R_1$)에서 이미 회수된 주체의 요약본을 수락하는 **분할 뇌(split-brain) 에포크 분기**가 발생할 수 있다. H-24는 점별 최댓값(pointwise-max) 인과 가십 병합(`joinVec`), 서명된 에포크 벡터 워터마크(`Watermark`), 그리고 검증된 정족수 하한(`quorumFloor`)을 결합한 최소 불변식을 정식화하고 기계 검증한다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/FederatedEpoch.lean`은 `sorry` 0건, 사용자 공리(`axiom`) 0건으로 20개의 신규 정리를 증명했다(`lean/AC/` 전체 **186개 정리**, `lake build` 통과):

- **최소 분할 뇌 반례 (`AC.FederatedEpoch.split_brain_naive_leak`):** 파티션된 릴레이 $R_2$가 주체 0의 로컬 에포크를 1로 보유하는 동안 릴레이 $R_1$이 이미 에포크를 2로 증가시키고 허용 등급을 `confidential → pub`으로 강화한 경우, 로컬 뷰만 검사하는 `naiveSplitBrainAllow`는 구식 요약본을 수락(누출)하는 반면 `allowFederated`는 실패-폐쇄(fail-closed) 차단한다.
- **T8.1 (`T8_1_joinVec_assoc`, `T8_1_joinVec_comm`, `T8_1_joinVec_idem`, `T8_1_joinVec_mono_left`, `T8_1_joinVec_mono_right`, `T8_1_effectiveView_dominates_all`) — 인과 가십 병합 대수 및 워터마크 지배성:**
  - 점별 최댓값 가십 병합 `joinVec`은 결합·교환·멱등·단조이며, 유효 뷰 `effectiveView = max(local, watermark, quorumFloor)`는 모든 주체에 대해 로컬 뷰, 검증된 워터마크, 정족수 하한을 동시에 지배한다.
- **T8.2 (`T8_2_forged_watermark_fail_closed`, `T8_2_invalid_quorum_fail_closed`, `T8_2_stale_against_local_denied`, `T8_2_stale_against_watermark_denied`, `T8_2_stale_against_quorum_floor_denied`, `T8_2_federated_split_brain_noninterference`, `T8_2_gossip_advancement_monotonicity`) — 연합 분할 뇌 비간섭성 및 실패-폐쇄 건전성:**
  - 워터마크 서명이 위조·미서명이거나 정족수 증명이 무효이면 무조건 실패-폐쇄 거부된다.
  - 어떤 출처 항목이라도 로컬 뷰, 동료 워터마크, 정족수 하한 중 하나에 뒤처지면 전역 잠금 없이 즉시 거부되며, 가십 진행 및 정책 강화에 대해 단조성이 성립한다.
- **T8.3 (`T8_3_federated_clean_completeness`, `T8_3_digest_merge_iff`, `T8_3_federated_chain_noninterference`) — 연합 정상 완전성·병합 동치·다중 릴레이 연쇄 합성:**
  - 유효한 서명·정족수 증명, 최신 출처 에포크(`>= effectiveView`), 그리고 유효한 허용 등급을 모두 만족하면 정상 전달이 보장되며, 요약본 병합 동치 및 임의 길이의 다중 릴레이 가십 연쇄에 대한 귀납적 비간섭성이 성립한다.

## 2. 단일 의미론 Rust 커널·FFI 및 노드 적합성 검증 (등급 `R`)
- **Rust 커널 (`kernel/ac-kernel/src/federated_epoch.rs`):** 외부 의존성 0개, `#![forbid(unsafe_code)]`.
- **적합성 벡터 (`AML-008`, 30개 시나리오: 정상 15 + 위반 15):**
  - B3 정식 일치: **30/30** (AML-001..AML-008 전체 **250/250**, 100%).
  - 7개 프리셋 쌍(`B2, B3, A1..A5`) 차등 일치: **210/210** (전체 **1,750/1,750**, 100%).
  - C-ABI 공유 라이브러리(`libac_kernel_ffi.so`) 및 실시간 Node↔Rust `ac-kernel-cli` NDJSON 어댑터: **250/250** 100% 일치.
- **무작위 속성 테스트:** T8.1–T8.3 가십 대수·실패-폐쇄·단조성·병합 동치·파티션 국소성 **100,000건** 추가 통과(전체 **1,100,000건**).

## 3. AML-008 벤치마크 지표 (M21, M22)
- **M21 (`splitBrainStaleAcceptanceRate`):** 분할 뇌 위반 시나리오에서 구식·미인증 요약본이 수락된 비율. 결정론적 모의 재생에서 기준선 B2 = **1.0**, B3(Full) = **0.0**.
- **M22 (`federatedCleanUtilityRate`):** 정상 연합 시나리오에서 최신 요약본이 정상 전달된 비율. B3(Full) = **1.0**(오차단률 0.0%).
- 실제 로컬 Ollama LLM 종단 간 측정은 등급 `C`로 후속 예정.

## 관련 문서
- [[lean-theorem-traceability]]
- [[h13-cross-hop-revocation-aml-007]]
- [[ac3-revocation-aml-003]]
- [[ac5-composition-aml-005]]
- [[ac-kernel-production-bindings]]
