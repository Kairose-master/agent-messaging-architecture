---
title: "H-39 동적 서명자 집합 재구성 및 에포크 전환 키 교체 건전성 (T13.1–T13.3) & AML-013"
slug: "h39-reconfigurable-quorum-clock-aml-013"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-39 동적 서명자 집합 재구성 및 에포크 전환 키 교체 건전성 (T13.1–T13.3) & AML-013

H-34(T12.1–T12.3)는 `expectedEpoch` 안에서 정족수 구성원 `n >= 3f+1`이 **고정**되어 있을 때 검증자 간 중앙값 합의를 보장한다. 에포크 전환 `e -> e+1`에서 서명자가 가입·탈퇴하거나 키를 교체하거나 이중 발언 증거로 폐기될 때, 새 명부를 그 새 정족수의 보증만으로 신뢰하는 단순 재구성은 손상된 이전 에포크 서명자가 교체 이후 명부를 위조하거나, 폐기된 이중 발언자를 다시 넣거나, 에포크를 되돌리거나, 교체 이후 표본을 계속 제공하도록 허용한다. H-39는 신뢰된 에포크 `e` 명부에 고정된 **결합 인계 인증서**를 요구한다. 즉 이전 정족수 승인(서로 다르고 폐기되지 않은 앵커 구성원, 앵커 엄격 과반 이상이며 `>= 2*fOld+1`), 새 정족수 보증(서로 다른 활성 새 명부 구성원, 새 명부 엄격 과반 이상이며 `>= 2*fNew+1`), 단조 에포크 고정(`toEpoch = anchorEpoch + 1`), 증거로 뒷받침되고 활성 `e+1` 명부에서 제외되는 폐기, 두 검증자 인증서의 공동 관측 일관성, 그리고 에포크 `e+1`에 바인딩된 활성 `e+1` 구성원의 교체 이후 표본을 확인한 뒤 교체 이후 결함 한계로 AC-12 모니터에 위임한다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/ReconfigurableQuorumClock.lean`은 `sorry` 0건과 사용자 정의 `axiom` 0건으로 38개 신규 정리를 증명한다(`lean/AC/` 전체 **347개 정리**, `lake build` 통과):

- **T13.1 (`T13_1_forged_handoff_without_old_quorum_naive_accepts`, `T13_1_revoked_equivocator_readmitted_naive_accepts`, `T13_1_epoch_rollback_naive_accepts`, `T13_1_stale_revoked_signer_sample_naive_accepts`, `T13_1_stale_epoch_sample_naive_accepts`, `T13_1_split_brain_handoff_naive_accepts`, `T13_1_joint_handoff_soundness`, `T13_1_revoked_excluded_from_new_roster`, `T13_1_revocation_requires_equivocation_evidence`, `T13_1_monotonic_epoch_anchoring`, `T13_1_post_rotation_forgery_impossibility`, `T13_1_missing_old_quorum_fail_closed`, `T13_1_missing_new_endorsement_fail_closed`, `T13_1_stale_or_revoked_signer_sample_fail_closed`, `T13_1_stale_epoch_sample_fail_closed`) — 결합 정족수 인계 건전성 및 교체 이후 위조 불가능성:**
  - 구성적 증인을 통해 새 정족수만 확인하는 단순 기준선이 이전 정족수 승인 없는 위조 인계, 폐기된 이중 발언자 재가입, 에포크 롤백, 교체 이후 구식·폐기 서명자 및 구식 에포크 표본, 스플릿-브레인 인계를 수락함을 보인다.
  - B3에서는 수락된 모든 인계가 이전 정족수 승인과 새 정족수 보증을 갖추고, 신뢰된 앵커에서 정확히 `e -> e+1`로 진행하며, 폐기된 이중 발언자(증거로 뒷받침된 폐기)를 활성 `e+1` 명부에서 배제하고, 두 검증자의 수락된 모든 표본은 에포크 `e+1`에 바인딩된 활성·비폐기 `e+1` 구성원에게서 나온다.
- **T13.2 (`T13_2_consistent_certs_agree_on_roster`, `T13_2_old_quorum_intersection`, `T13_2_handoff_non_equivocation_implies_consistency`, `T13_2_cross_verifier_roster_and_median_agreement`, `T13_2_split_brain_handoff_fail_closed`, `T13_2_invalid_handoff_fail_closed`, `T13_2_cross_verifier_cert_symmetry`) — 검증자 간 에포크 전환 명부 및 중앙값 합의:**
  - 일관된 인증서는 정규 `e+1` 명부, 폐기 집합, `fNew`, 목표 에포크에 합의한다.
  - 같은 에포크 `e` 앵커에서 나온 임의의 두 유효 인계의 이전 정족수 승인은 서로 교차하므로(엄격 과반 교차), 인계 비이중발언은 일관성을 함의한다.
  - 공동 관측 하에 수락하는 두 정직 검증자는 활성 `e+1` 명부, 폐기 집합, 정족수 중앙값에 합의하며, 스플릿-브레인 또는 무효 인계 인증서는 실패-폐쇄된다.
- **T13.3 (`T13_3_epoch_reconfigured_lease_noninterference`, `T13_3_clean_rotation_completeness`, `T13_3_clean_rotation_witness`, `T13_3_digest_merge_iff`, `T13_3_partition_locality`) — 에포크 재구성 임대 비간섭성:**
  - 에포크 전환에 걸친 공동 관측에서 수락은 모든 표본이 활성 구성원이며 에포크 `e+1`에 바인딩되어 있고, 두 중앙값이 일치하며, 이중 발언이 없고, 중앙값 임대가 신선하며, 모든 요약본 항목이 허용됨을 함의한다. 따라서 비밀 의존적인 구식 에포크 또는 폐기 서명자 표본이 요약본 누출을 일으킬 수 없다.
  - 정상 교체는 수락되며(구성적 증인), 요약본 병합 동치와 무관 주체 분할 국소성이 성립한다.

## 2. 단일 의미론 커널 일치 및 AML-013 스위트 (등급 `R`)
- **Rust `ac-kernel::reconfigurable_quorum_clock`**(`#![forbid(unsafe_code)]`, 외부 의존성 0개), **C-ABI FFI**(`libac_kernel_ffi.so`), **실시간 Node.js `ac-kernel-cli` NDJSON 어댑터**가 `AML-013` B3 기준 **30/30**(AML-001..AML-013 합계 **400/400**) 및 7개 프리셋 **210/210**(전체 **2,800/2,800**) 100% 일치를 달성했다.
- **단위·속성 기반 검증:** 모듈 단위 테스트 5건, `prop_ac13_reconfigurable_quorum_clock_invariants_100k`가 T13.1–T13.3 무작위 검사 100,000건(전체 **1,600,000건**)을 통과했다.
- **AML-013 결정론적 모의 재생(30개 시나리오: 정상 15 + 위반 15):**
  - 기준선 **B0/B1/B2**는 재구성 위조 위반 노출률 **M31 = 1.0**을 보인다.
  - 전체 모니터 **B3**는 **M31 = 0.0**, 정상 에포크 교체 전달률 **M32 = 1.0**, 오차단률 **0.0%**를 달성했다.
  - 실제 로컬 LLM Ollama 측정은 등급 `C`로 후속 예정되어 있다.

## 관련 문서
- [[h34-equivocation-quorum-clock-aml-012]]
- [[h32-byzantine-quorum-clock-aml-011]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
