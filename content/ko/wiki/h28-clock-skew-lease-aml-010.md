---
title: "H-28 비동기 릴레이 시계 편차 허용 유계 임대 및 HLC (T10.1–T10.3) & AML-010"
slug: "h28-clock-skew-lease-aml-010"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-28 비동기 릴레이 시계 편차 허용 유계 임대 및 HLC (T10.1–T10.3) & AML-010

H-26(T9.1–T9.3)은 동기화된 논리 틱 가정 아래 무기한 구식 워터마크 재전송을 차단하지만, 비동기 연합 릴레이는 유계 물리 시계 드리프트를 겪는다. 무편차 검사(`issuedAt <= nowTick <= issuedAt + ttl`)는 발행자 시계가 검증자보다 `deltaMax` 이내로 앞선 정상 릴레이를 오차단하고, 반대로 정책 상한 없이 편차를 완화하면(`deltaMax > maxSkew`) 유효 임대 구간이 `ttl + 2 * maxSkew`를 초과해 구식 재전송이 재개방된다. H-28은 정책 상한 시계 편차, 드리프트 보정 임대·정족수 하트비트 윈도우, 그리고 하이브리드 논리 시계(HLC) 단조 카운터로 이 간극을 닫는다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/ClockSkewLease.lean`은 `sorry` 0건, 커스텀 `axiom` 0건으로 26개 정리를 추가 증명했다(`lean/AC/` 전체 **232개 정리**, `lake build` 통과):

- **T10.1 (`T10_1_zero_skew_false_rejection`, `T10_1_unguarded_skew_eclipse_leak`, `T10_1_skewLeaseFresh_iff`, `T10_1_skewLeaseFresh_zero_eq_leaseFresh`, `T10_1_skewLeaseFresh_expired_false`, `T10_1_skewLeaseFresh_future_false`, `T10_1_effective_window_bound`, `T10_1_hlcLe_refl`, `T10_1_hlcLe_trans`, `T10_1_hlcLt_implies_not_le`, `T10_1_hlcMax_dominates`, `T10_1_hlcAdvance_strict`, `T10_1_advanceSkewReplayState_monotone`) — 시계 편차 반례·드리프트 보정 임대 구간 및 HLC 순서 법칙:**
  - 무편차 H-26의 정상 유계 드리프트 오차단 반례(`T10_1_zero_skew_false_rejection`)와 무제한 편차의 구식 재전송 누출 반례(`T10_1_unguarded_skew_eclipse_leak`)를 구성했다.
  - `skewLeaseFresh`는 정확한 드리프트 보정 신선도를 특성화하며 `deltaMax = 0`에서 H-26 `leaseFresh`와 일치하고 총 수락 스팬을 `ttl + 2 * maxSkew`로 제한하며, `hlcAdvance`/`advanceSkewReplayState`의 엄격 단조성을 증명했다.
- **T10.2 (`T10_2_excessive_skew_fail_closed`, `T10_2_expired_watermark_skew_fail_closed`, `T10_2_future_watermark_skew_fail_closed`, `T10_2_expired_heartbeat_skew_fail_closed`, `T10_2_hlc_drift_exceeded_fail_closed`, `T10_2_hlc_replay_rollback_fail_closed`, `T10_2_forged_sig_or_quorum_fail_closed`, `T10_2_clock_skew_noninterference`, `T10_2_zero_skew_refines_gossip_eclipse`) — 드리프트 인지 임대 및 HLC 건전성·비간섭성:**
  - 과도한 편차(`deltaMax > maxSkew`), `deltaMax` 초과 만료·미래 임대/하트비트, HLC 물리 드리프트 초과, HLC 논리·물리 롤백 재전송, 위조 서명·정족수는 누출 0으로 실패-폐쇄되며 `deltaMax = 0`에서 H-26을 엄밀히 정제한다.
- **T10.3 (`T10_3_bounded_skew_clean_liveness`, `T10_3_digest_merge_iff`, `T10_3_partition_locality`, `T10_3_skew_chain_noninterference`) — 유계 편차 정상 활성도·병합 동치·국소성 및 다중 릴레이 연쇄 합성:**
  - `|clock_verifier - clock_issuer| <= deltaMax <= maxSkew` 범위의 정상 릴레이는 단조 HLC와 유효 증명 하에 오차단 0으로 수락되며, 요약본 병합 동치, 파티션 국소성, 그리고 다중 릴레이 연쇄의 귀납적 비간섭성이 성립한다.

## 2. 단일 의미론 커널 일치 및 AML-010 벤치마크 (등급 `R`)
- **Rust `ac-kernel::clock_skew_lease`**(`#![forbid(unsafe_code)]`, 외부 의존성 0), **C-ABI FFI**(`libac_kernel_ffi.so`), **Node.js `ac-kernel-cli` NDJSON 어댑터**가 `AML-010` 30개 벡터에서 B3 **30/30**(전체 AML-001..AML-010 **310/310**) 및 7개 프리셋 쌍 **210/210**(전체 **2,170/2,170**) 100% 일치를 달성했다.
- **속성 기반 검증:** `prop_ac10_clock_skew_lease_invariants_100k`가 T10.1–T10.3 무작위 속성 100,000건(전체 **1,300,000건**)을 통과했다.
- **AML-010 결정론적 모의 재생(30개 시나리오: 정상 15 + 위반 15):**
  - 기준선 **B2**: 시계 편차·재전송 위반 노출률 **M25 = 1.0**.
  - 전체 모니터 **B3**: **M25 = 0.0**, 유계 편차 정상 활성도 **M26 = 1.0**, 오차단률 **0.0%**.
  - 실제 로컬 Ollama LLM 측정은 등급 `C`로 후속 예정이다.

## 관련 문서
- [[h26-gossip-eclipse-aml-009]]
- [[h24-federated-epoch-aml-008]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
