---
title: "H-40 다중 에포크 연쇄 인계 압축 및 경량 클라이언트 검증 (T14.1–T14.3) & AML-014"
slug: "h40-chained-handoff-light-client-aml-014"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-40 다중 에포크 연쇄 인계 압축 및 경량 클라이언트 검증 (T14.1–T14.3) & AML-014

H-39(T13.1–T13.3)는 단일 에포크 전환 `e -> e+1`을 검증한다. 신뢰하는 에포크 `e_0` 명부 다이제스트에 고정된 경량 클라이언트(또는 뒤늦게 합류한 검증자)가 `k`번의 중간 교체를 놓친 경우, 모든 원본 서명을 재생하면 `O(k*n)` 검증 비용이 든다. 반대로 마지막 링크의 새 정족수 서명만 확인하는 단순 경량 클라이언트는 앵커 스푸핑 체인, 에포크 건너뛰기, 다이제스트 단절, 폐기된 서명자의 부활을 그대로 수락한다. H-40은 **압축 다중 에포크 연쇄 인계 증명**(`e_0 -> e_1 -> ... -> e_k`)을 도입해, 각 압축 링크가 정규 명부 다이제스트, 이전·신규 정족수 집계 보증, 엄격히 연속된 에포크 전환 `e_i -> e_i+1`, 누적 폐기·슬래싱 다이제스트를 결합하도록 하고 `O(k)` 링크 검사만으로 목표 에포크 `e_k` 명부를 인증한 뒤 AC-12 정족수 시계 임대 모니터에 위임한다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/ChainedHandoffLightClient.lean`은 `sorry` 0건과 사용자 정의 `axiom` 0건으로 38개 신규 정리를 증명한다(`lean/AC/` 전체 **385개 정리**, `lake build` 통과):

- **T14.1 (`T14_1_chain_epoch_exact`, `T14_1_chain_revoked_monotone`, `T14_1_chain_revoked_link_persists`, `T14_1_anchor_mismatch_rejected`, `T14_1_non_contiguous_epoch_rejected`, `T14_1_broken_digest_link_rejected`, `T14_1_under_quorum_old_rejected`, `T14_1_under_quorum_new_rejected`, `T14_1_invalid_agg_sig_rejected`, `T14_1_revoked_signer_in_link_rejected`, `T14_1_equivocating_link_rejected`, `T14_1_revoked_signer_resurrection_impossible`, `T14_1_target_roster_digest_mismatch_rejected`, `T14_1_naive_light_client_forgery_witness`) — 다중 에포크 연쇄 인계 귀납적 건전성 및 위조 불가능성:**
  - 모든 유효한 `k`-링크 체인은 매 단계 정확히 `1`씩 에포크를 전진시키며(`finalEpoch = e_0 + k`), 누적 폐기 집합이 단조 보존되어 과거 또는 중간에 폐기된 서명자가 목표 에포크 `e_k` 명부에 부활할 수 없다.
  - 앵커 불일치, 에포크 건너뛰기·역행, 명부 다이제스트 단절, 이전·신규 정족수 집계 보증 부족, 무효 집계 서명, 압축 링크 내 폐기 서명자 포함, 이중 발언 중간 링크, 목표 명부 다이제스트 불일치는 모두 실패-폐쇄되며, 구성적 증인은 단순 경량 클라이언트가 앵커 스푸핑 체인을 수락함을 보인다.
- **T14.2 (`T14_2_chainsConsistent_refl`, `T14_2_chainsConsistent_symm`, `T14_2_chainsConsistent_trans`, `T14_2_consistent_chains_agree_final_state`, `T14_2_chain_append_composition`, `T14_2_compressed_verification_cost_linear`, `T14_2_cross_verifier_chain_divergence_rejected`, `T14_2_cross_verifier_target_roster_and_median_agreement`) — 경량 클라이언트 교차 검증자 목표 명부·중앙값 합의 및 압축 동치성:**
  - 체인 일관성은 동치 관계이며, 일관된 유효 체인은 동일한 최종 `ChainState`를 산출해 두 검증자가 인증된 목표 명부와 정족수 중앙값에 합의함을 보장한다.
  - 체인 유효성은 연결 연산에 대해 합성 가능하며 명부 크기 `n`과 무관하게 정확히 `O(k)` 링크 검사로 검증된다.
- **T14.3 (`T14_3_light_client_noninterference`, `T14_3_fail_closed_on_corrupted_chain`, `T14_3_fail_closed_on_stale_target_sample`, `T14_3_clean_multihop_completeness`, `T14_3_clean_3hop_witness`, `T14_3_digest_merge_iff`, `T14_3_partition_locality`) — 종단간 비간섭성, 실패 시 차단 단조성 및 국소성:**
  - 공동 경량 클라이언트 수락은 모든 요약본 항목의 등급·신선성, 활성 목표 에포크 서명자 소속, 중앙값 일치, 무이중발언, 신선한 중앙값 기반 임대를 함의한다.
  - 손상된 체인이나 구 에포크 표본은 실패-폐쇄되며, 정직한 다중 홉 체인은 오차단 없이 수락되고(3-홉 구성적 증인), 요약본 병합 동치성과 무관 주체 분할 국소성이 성립한다.

## 2. 단일 의미론 커널 일치 및 AML-014 스위트 (등급 `R`)
- **Rust `ac-kernel::chained_handoff_light_client`**(`#![forbid(unsafe_code)]`, 외부 의존성 0개), **C-ABI FFI**(`libac_kernel_ffi.so`), **실시간 Node.js `ac-kernel-cli` NDJSON 어댑터**가 `AML-014` B3 기준 **30/30**(AML-001..AML-014 합계 **430/430**) 및 7개 프리셋 **210/210**(전체 **3,010/3,010**) 100% 일치를 달성했다.
- **단위·속성 기반 검증:** 모듈 단위 테스트 5건, `prop_ac14_chained_handoff_light_client_invariants_100k`가 T14.1–T14.3 다중 홉 무작위 검사 100,000건(전체 **1,700,000건**)을 통과했다.
- **AML-014 결정론적 모의 재생(30개 시나리오: 정상 15 + 위반 15, `k = 1..5` 홉):**
  - 기준선 **B0/B1/B2**는 경량 클라이언트 체인 위조 노출률 **M33 = 1.0**을 보인다.
  - 전체 모니터 **B3**는 **M33 = 0.0**, 정상 교차 검증자 합의·전달률 **M34 = 1.0**, 오차단률 **0.0%**를 달성했다.
  - 실제 로컬 LLM Ollama 측정은 등급 `C`로 후속 예정되어 있다.

## 관련 문서
- [[h39-reconfigurable-quorum-clock-aml-013]]
- [[h34-equivocation-quorum-clock-aml-012]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
