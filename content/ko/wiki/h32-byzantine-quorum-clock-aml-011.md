---
title: "H-32 중앙값 타임스탬프 정족수 집계 및 비잔틴 서명자 편차-분산 내성 (T11.1–T11.3) & AML-011"
slug: "h32-byzantine-quorum-clock-aml-011"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-32 중앙값 타임스탬프 정족수 집계 및 비잔틴 서명자 편차-분산 내성 (T11.1–T11.3) & AML-011

H-28(T10.1–T10.3)은 정책 상한이 적용된 편차 `deltaMax`로 임대 신선도를 제한하지만, 여전히 단일 증명 타임스탬프를 임대 기준점으로 신뢰한다. `n`개 서명자 중 최대 `f`개가 비잔틴이면 단일 서명자·최댓값·최솟값·평균 같은 단순 기준점은 임의로 이동될 수 있다. `+deltaMax`/`+large` 부풀리기는 만료되었거나 폐기 이후인 임대를 신선한 것처럼 보이게 하고, `-deltaMax`/`-large` 끌어내리기는 조기 기준점을 만든다. H-32는 드리프트 보정 임대 구간의 기준점을 오름차순 정렬 정족수의 **절사 중앙값** `s[(n-1)/2]`로 정하고, `n >= 3f + 1`과 서명자 ID 중복 금지를 요구하며, **절사 코어 분산** `s[n-1-f] - s[f] <= 2 * maxSkew`를 제한한다. 에포크 벡터 워터마크와 단조 시퀀스 신선도는 유지한다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/ByzantineQuorumClock.lean`은 `sorry` 0건, 사용자 정의 `axiom` 0건으로 신규 정리 39개를 증명한다(`lean/AC/` 전체 **271개 정리**, `lake build` 통과):

- **T11.1 (`T11_1_honest_hull_bracketing`, `T11_1_trimmed_core_dispersion_le_hull`, `T11_1_median_in_trimmed_core`, `T11_1_dispersion_cap_of_honest_hull`, `T11_1_byzantine_inflation_immunity`, `T11_1_naive_max_inflation_counterexample`, `T11_1_naive_min_deflation_counterexample`, `T11_1_sorted_witness`) — 정직 구간 포함 / 비잔틴 편차 부풀리기 면역:**
  - 정족수 타임스탬프 중 최소 `n - f`개가 `[lo, hi]`에 있고 `n >= 3f + 1`이면, 절사 코어와 절사 중앙값은 (최대 `f`개의) 비잔틴 타임스탬프와 무관하게 `[lo, hi]` 안에 있다.
  - 절사 코어 분산은 `hi - lo` 이하이며, `hi <= lo + 2 * maxSkew`이면 상한 `<= 2 * maxSkew`가 자동으로 성립한다. 단순 최댓값·최솟값·단일 서명자 기준점은 임의로 부풀리거나 끌어내릴 수 있다.
- **T11.2 (`T11_2_quorum_underflow_fail_closed`, `T11_2_duplicate_signer_fail_closed`, `T11_2_excessive_skew_fail_closed`, `T11_2_dispersion_exceeded_fail_closed`, `T11_2_expired_median_lease_fail_closed`, `T11_2_future_median_anchor_fail_closed`, `T11_2_expired_median_heartbeat_fail_closed`, `T11_2_stale_sequence_fail_closed`, `T11_2_forged_sig_or_quorum_fail_closed`, `T11_2_stale_provenance_fail_closed`, `T11_2_byzantine_quorum_noninterference`, `T11_2_honest_hull_lease_envelope`) — 분산 제한 임대 건전성 / 비간섭성:**
  - 정족수 미달, 중복 서명자 ID, 과도한 편차, `2 * maxSkew` 초과 절사 코어 분산, 중앙값 기준 만료·미래 임대/하트비트, 오래된 시퀀스, 위조 증명, 폐기 이후 출처는 모두 실패-폐쇄된다.
  - 수락은 비잔틴 한계, 서명자 중복 없음, 제한된 분산, 중앙값 기준 신선도, 단조 시퀀스, 최신 출처를 보장하며, 정직 구간 조건에서는 수락된 임대가 정직 구간 범위 안에 있다.
- **T11.3 (`T11_3_honest_quorum_completeness`, `T11_3_honest_skew_window_completeness`, `T11_3_byzantine_outlier_liveness_witness`, `T11_3_digest_merge_iff`) — 정직 정족수 완전성:**
  - `n - f`개 이상의 정직 서명자가 `[t_true - maxSkew, t_true + maxSkew]` 안에 있으면 분산 상한이 자동으로 성립하고, `f`개의 임의 비잔틴 타임스탬프에도 유효하고 신선한 임대가 오차단 없이 수락된다.
  - 요약본 병합은 두 구성요소가 모두 허용될 때에만 허용된다.

## 2. 단일 의미론 커널 일치 및 AML-011 벤치마크 (등급 `R`)
- **Rust `ac-kernel::byzantine_quorum_clock`**(`#![forbid(unsafe_code)]`, 외부 의존성 0), **C-ABI FFI**(`libac_kernel_ffi.so`), **Node.js `ac-kernel-cli` NDJSON 어댑터**가 `AML-011` 30개 벡터에서 B3 **30/30**(전체 AML-001..AML-011 **340/340**) 및 7개 프리셋 쌍 **210/210**(전체 **2,380/2,380**) 100% 일치를 달성했다.
- **속성 기반 검증:** `prop_ac11_byzantine_quorum_clock_invariants_100k`가 T11.1–T11.3 무작위 속성 100,000건(전체 **1,400,000건**)을 통과했다.
- **AML-011 결정론적 모의 재생(30개 시나리오: 정상 15 + 위반 15):**
  - 기준선 **B2**: 비잔틴 편차 임대 위반 노출률 **M27 = 1.0**.
  - 전체 모니터 **B3**: **M27 = 0.0**, `f`개 비잔틴 이상치 하의 정직 정족수 정상 전달률 **M28 = 1.0**, 오차단률 **0.0%**.
  - 실제 로컬 Ollama LLM 측정은 등급 `C`로 후속 예정이다.

## 관련 문서
- [[h28-clock-skew-lease-aml-010]]
- [[h26-gossip-eclipse-aml-009]]
- [[lean-theorem-traceability]]
- [[ac-kernel-production-bindings]]
