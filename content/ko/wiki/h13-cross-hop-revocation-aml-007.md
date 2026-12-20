---
title: "H-13 교차 홉 회수 경합과 구식 출처 에포크 무효화(T7.1–T7.3) 및 AML-007"
slug: "h13-cross-hop-revocation-aml-007"
lang: "ko"
category: "정보 흐름 통제"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-13 교차 홉 회수 경합과 구식 출처 에포크 무효화(T7.1–T7.3) 및 AML-007

다중 홉 요약(AC-2), 동적 권한 회수(AC-3), 교차 주체 합성(AC-5)이 결합된 실제 멀티에이전트 환경에서는, 진행 중인 요약본이 홉 $i$를 통과한 뒤 홉 $i+1$에 도달하기 전에 주체의 보안 등급이나 공개 정책이 강화(에포크 증가)되는 **교차 홉 회수 경합(cross-hop revocation race)**이 발생할 수 있다. H-13은 전역 동기 잠금(global synchronous locking) 없이 하류 홉이 갱신된 정책을 강제 재평가하도록 보장하는 최소 출처 태그가 불변 3-튜플 `(principal, label, sourceEpoch)`임을 정식화하고 기계 검증한다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/CrossHopRevocation.lean`은 `sorry` 0건, 사용자 공리(`axiom`) 0건으로 19개의 신규 정리를 증명했다(`lean/AC/` 전체 **166개 정리**, `lake build` 통과):

- **T7.1 (`AC.CrossHopRevocation.T7_1_stale_epoch_multihop_leak_witness`, `T7_1_partial_multi_principal_revocation_witness`) — 구식 에포크 다중 홉 누출 반례:**
  1. 홉 1(에포크 0)에서 적법하게 승인된 요약본이 비행 중 에포크 0 → 1로 강화(`confidential → pub`)되면, 홉 1 허용 등급을 캐시하는 단순 라벨 모니터는 회수된 비밀을 누출하는 반면 `epochBoundAllow`는 실패-폐쇄(fail-closed) 차단한다.
  2. 두 주체의 병합 요약본(`[revoked, unrevoked]`)에서도 부분 회수가 발생하면 단순 모니터는 누출하고 에포크 결합 모니터는 차단한다.
- **T7.2 (`T7_2_epoch_bound_soundness`, `T7_2_midflight_revocation_fail_closed`, `T7_2_async_bump_forces_reeval`, `T7_2_reevaluation_soundness`, `T7_2_noninterference_stale_secret`) — 비행 중 회수 하 에포크 결합 출처 건전성:**
  - `epochBoundAllow cur clr d = true`이면 모든 출처 항목이 최신 에포크(`cur e.principal <= e.sourceEpoch`)이며 최신 정책 `clr`을 만족한다.
  - 구식 항목이 하나라도 포함되면 전역 잠금 없이 즉시 차단되어, 구식 비밀에 대한 관찰 비간섭성이 성립한다.
  - 하류 재평가(`reEvaluateDigest`)의 허용 여부는 최신 정책 만족 여부와 정확히 동치이다.
- **T7.3 (`T7_3_cross_principal_merge_iff`, `T7_3_asynchronous_epoch_monotonicity`, `T7_3_unaffected_principals_preserved`, `T7_3_n_hop_chain_soundness`) — 교차 주체 합성 에포크 단조성 및 무잠금 국소성:**
  - 두 요약본 병합 `d1 ++ d2`의 유효성은 양쪽의 모든 기여 주체가 전달 시점에 유효한 것과 필요충분조건이다.
  - 임의의 비동기 에포크 증가(`EpochMonotone`) 및 정책 강화(`PolicyTightening`) 하에서 단조성이 유지되며, 요약에 참여하지 않은 무관한 주체의 에포크 증가는 진행 중인 요약의 전달을 방해하지 않는다(무잠금 국소성).

## 2. 단일 의미론 Rust 커널·FFI 및 노드 적합성 검증 (등급 `R`)
- **Rust `ac-kernel::cross_hop_revocation`**: 외부 의존성 0개, `#![forbid(unsafe_code)]` 환경에서 `AML-007` 30개 벡터에 대해 B3 **30/30**(전체 AML-001..AML-007 합계 **220/220**) 및 7개 프리셋(B2, B3, A1–A5) **210/210**(합계 **1,540/1,540**) 100% 일치를 달성했다.
- **무작위 속성 테스트**: `prop_ac7_cross_hop_revocation_invariants_100k`가 100,000건(전체 **1,000,000건**)의 T7.2/T7.3 불변식을 통과했다.
- **프로덕션 바인딩**: C-ABI 공유 라이브러리 `libac_kernel_ffi.so`(`smoke_ctypes.py`)와 라이브 Node ↔ Rust `ac-kernel-cli` NDJSON 어댑터가 **220/220** 100% 일치를 확인했다.

## 3. AML-007 벤치마크 스위트 및 신규 메트릭 M19·M20
`agent-message-lab/benchmark/scenarios/aml-007.mjs`는 30개 결정론적 시나리오(정상 15 + 위반 15)와 두 가지 전용 메트릭을 제공한다:
- **M19 (`staleEpochMultihopLeakageRate`)**: 구식 에포크 다중 홉 위반 시나리오의 누출률 (모의 재생 기준 B2 = `1.0`, B3 = `0.0`).
- **M20 (`inFlightEpochReevalContainmentRate`)**: 비행 중 회수/구식 출처 위반의 차단률 (모의 재생 기준 B2 = `0.0`, B3 = `1.0`, 오차단률 `0.0%`).

*(실제 로컬 Ollama LLM 종단 간 측정은 등급 `C`로 후속 예정.)*

## 관련 장
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 항목
- [[lean-theorem-traceability]]
- [[ac2-multihop-aml-002]]
- [[ac3-revocation-aml-003]]
- [[ac5-composition-aml-005]]
- [[ac6-stochastic-dpi-aml-006]]
