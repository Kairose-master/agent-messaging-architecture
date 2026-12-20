---
title: "H-34 이중 발언 내성 서명 타임스탬프 표본 및 검증자 간 중앙값 합의 (T12.1–T12.3) & AML-012"
slug: "h34-equivocation-quorum-clock-aml-012"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-34 이중 발언 내성 서명 타임스탬프 표본 및 검증자 간 중앙값 합의 (T12.1–T12.3) & AML-012

H-32(T11.1–T11.3)는 서명자 타임스탬프가 단순 증명 틱일 때 단일 검증자의 정직 구간 포함과 분산 내성을 보장한다. 그러나 비잔틴 서명자가 **이중 발언(equivocation)** — 동일한 `(signerId, seq, epoch)`에 대해 두 정직 검증자에게 서로 다른 타임스탬프를 전송 — 하거나 이전 시퀀스·에포크의 구식 서명 표본을 재전송하면, 단일 검증자 H-32(B2)는 서로 다른 절사 중앙값(`medA != medB`)과 스플릿-브레인 임대 판정(`allowA != allowB`)을 낳는다. H-34는 모든 서명 타임스탬프 표본을 `(signerId, seq, epoch, timestamp, sigValid)`에 바인딩하고, 뷰별 서명자 유일성과 `(expectedSeq, expectedEpoch)` 신선도를 강제하며, 검증자 뷰 및 에코 트랜스크립트 전체에서 상충 타임스탬프를 탐지하고, 절사 중앙값·분산 평가 전에 검증자 간 에코 일관성 정규 표본 집합 일치를 요구한다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/EquivocationQuorumClock.lean`은 `sorry` 0건과 사용자 정의 `axiom` 0건으로 38개 신규 정리를 증명한다(`lean/AC/` 전체 **309개 정리**, `lake build` 통과):

- **T12.1 (`T12_1_equivocation_split_brain_counterexample`, `T12_1_forward_equivocation_split_brain_counterexample`, `T12_1_asymmetric_omission_split_brain_counterexample`, `T12_1_stale_seq_replay_b2_accepts`, `T12_1_stale_epoch_replay_b2_accepts`, `T12_1_ballot_stuffing_b2_accepts`) — B2 하의 이중 발언 스플릿-브레인 및 구식 재전송 반례:**
  - 구성적 증인을 통해 단일 검증자 H-32(B2)가 비잔틴 이중 발언 또는 비대칭 뷰 누락 하에서 중앙값 불일치(`medA != medB`)와 임대 판정 분열(`allowA != allowB`)을 겪으며, 구식 시퀀스·에포크 재전송과 중복 서명자 표 채우기를 수락함을 증명한다.
- **T12.2 (`T12_2_cross_verifier_median_agreement`, `T12_2_cross_verifier_dispersion_agreement`, `T12_2_equivocation_fail_closed`, `T12_2_view_divergence_fail_closed`, `T12_2_stale_seq_replay_fail_closed`, `T12_2_stale_epoch_replay_fail_closed`, `T12_2_ballot_stuffing_fail_closed`, `T12_2_invalid_sample_sig_fail_closed`, `T12_2_forged_attestation_fail_closed`, `T12_2_quorum_underflow_fail_closed`, `T12_2_dispersion_exceeded_fail_closed`, `T12_2_stale_provenance_fail_closed`, `T12_2_cross_verifier_decision_symmetry`, `T12_2_b3_noninterference_and_agreement`, `T12_2_honest_hull_bracketing_both_verifiers`) — B3 하의 검증자 간 중앙값 합의 및 구식 재전송 비간섭성:**
  - 에코 일관성 정규 표본 집합 일치는 동일한 정렬 타임스탬프, 동일한 절사 중앙값(`medA = medB`), 동일한 분산, 대칭적 판정(`allowA = allowB`)을 보장한다.
  - 이중 발언 증인, 뷰 분기, 구식 `(seq, epoch)` 재전송, 표 채우기, 무효 서명, 정족수 미달, 분산 초과, 폐기 이후 출처는 모두 실패-폐쇄되며 정직 구간 조건에서 두 검증자의 중앙값 모두 `[lo, hi]` 안에 놓인다.
- **T12.3 (`T12_3_honest_unanimous_completeness`, `T12_3_non_equivocating_outlier_liveness_witness`, `T12_3_digest_merge_iff`, `T12_3_partition_locality`) — 정직 만장일치 완전성 및 분할 국소성:**
  - 분산 상한과 신선한 임대 구간 내의 정직하고 에코 일관적인 `(signer, seq, epoch)` 바인딩 표본 집합은 `f`개의 비이중발언 비잔틴 이상치와 순서 뒤바뀜에도 오차단 없이 모든 정직 검증자에서 동일하게 수락된다.
  - 요약본 병합 동치와 무관 주체 분할 국소성이 성립한다.

## 2. 단일 의미론 커널 일치 및 AML-012 스위트 (등급 `R`)
- **Rust `ac-kernel::equivocation_quorum_clock`**(`#![forbid(unsafe_code)]`, 외부 의존성 0개), **C-ABI FFI**(`libac_kernel_ffi.so`), **실시간 Node.js `ac-kernel-cli` NDJSON 어댑터**가 `AML-012` B3 기준 **30/30**(AML-001..AML-012 합계 **370/370**) 및 7개 프리셋 **210/210**(전체 **2,590/2,590**) 100% 일치를 달성했다.
- **속성 기반 검증:** `prop_ac12_equivocation_quorum_clock_invariants_100k`가 T12.1–T12.3 무작위 검사 100,000건(전체 **1,500,000건**)을 통과했다.
- **AML-012 결정론적 모의 재생(30개 시나리오: 정상 15 + 위반 15):**
  - 기준선 **B0/B1/B2**는 이중 발언·스플릿-브레인 위반 노출률 **M29 = 1.0**을 보인다.
  - 전체 모니터 **B3**는 **M29 = 0.0**, 정직 검증자 간 합의·정상 전달률 **M30 = 1.0**, 오차단률 **0.0%**를 달성했다.
  - 실제 로컬 LLM Ollama 측정은 등급 `C`로 후속 예정되어 있다.

## 관련 문서
- [[h32-byzantine-quorum-clock-aml-011]]
- [[h28-clock-skew-lease-aml-010]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
