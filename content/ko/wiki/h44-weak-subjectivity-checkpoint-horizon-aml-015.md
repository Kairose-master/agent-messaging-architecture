---
title: "H-44 약주관성 체크포인트 지평선 및 장거리 사후 손상 상한 (T15.1–T15.3) & AML-015"
slug: "h44-weak-subjectivity-checkpoint-horizon-aml-015"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-44 약주관성 체크포인트 지평선 및 장거리 사후 손상 상한 (T15.1–T15.3) & AML-015

H-40(AC-14, T14.1–T14.3)은 신뢰하는 에포크 `e_0` 앵커로부터 압축 다중 에포크 연쇄 인계 증명(`e_0 -> e_1 -> ... -> e_k`)을 `O(k)` 링크 검사만으로 검증한다. 그러나 오랜 기간이 지나 언본딩 창(`e_cur - e_c > K_unbond`)이 지난 퇴역 에포크 `e_c` 서명자가 공모하면, 오래된 경량 클라이언트 앵커에 대해 구조적으로 유효해 보이는 대체 인계 체인을 위조하는 **장거리 사후 손상(long-range posterior-corruption) 공격**이 가능하다. H-44(AC-15)는 모든 경량 클라이언트 검증을 **약주관성 체크포인트 지평선** `0 < K_max <= K_unbond`과 **교차 검증자 앵커 신선성 합의**에 결합해 이 취약점을 닫는다.

## 핵심 형식 검증 결과 (증거 등급 L — Lean 4)
`agent-ifc-boundaries/lean/AC/WeakSubjectivity.lean`에 형식화(**신규 기계 검증 정리 30개**, `lean/AC/` 전체 **415개**, `sorry` 0건, 사용자 정의 공리 0건):

- **T15.1 (약주관성 지평선 건전성 및 장거리 사후 손상 불가능성):**
  - 오래된 체크포인트(`e_cur - e_c > K_max`), 미래 체크포인트(`e_c > e_cur`), 지평선 밖 목표 에포크, 잘못 설정된 지평선(`K_max == 0` 또는 `K_max > K_unbond`), 미신뢰·무효화 체크포인트에 앵커링된 체인은 AC-14에서 구조적으로 유효하더라도 AC-15에서 결정론적으로 거부된다(`T15_1_ac14_vs_ac15_long_range_forgery_witness`).
  - AC-15 수락은 두 검증자 모두 퇴역 키 손상 가능 구간 밖에 있음을 보장하며(`T15_1_posterior_corruption_impossibility`), 체인 길이를 `K_max <= K_unbond`로 제한한다(`T15_1_chain_span_within_unbonding`).
- **T15.2 (교차 검증자 앵커 신선성 합의 및 지평선 내 사후 상한 보존):**
  - `(epoch, rosterDigest, rosterSize, f, revokedDigest)`에 대한 체크포인트 일관성은 동치 관계이며, 검증자 A·B 간 불일치는 항상 차단된다(`T15_2_checkpoint_divergence_rejected`).
  - 공동 수락은 앵커와 목표 명부·중앙값의 완전 합의를 보장하고(`T15_2_cross_verifier_anchor_and_target_agreement`), 체크포인트 전진은 연령을 단조 감소시키며 지평선 유효성을 보존한다.
- **T15.3 (종단간 비간섭성, 지평선 축소 단조성 및 간헐 접속 경계 활성성):**
  - 수락은 비간섭성, 회수 서명자 부활 불가능, 신선한 임대를 함의한다(`T15_3_weak_subjectivity_noninterference`).
  - `K_max` 축소는 실패 시 차단 단조성을 만족한다(`T15_3_horizon_tightening_monotone`).
  - 정확히 경계 연령 `e_cur - e_c == K_max == K_unbond`에 재접속하는 간헐적 경량 클라이언트는 오차단 없이 수락된다(`T15_3_clean_boundary_liveness_witness`).
  - 다이제스트 병합 동치성(`T15_3_digest_merge_iff`)과 무관 주체 분할 국소성(`T15_3_partition_locality`)이 성립한다.

## Rust 참조 모니터 및 차분 일치 (증거 등급 R)
- 외부 의존성 없는 `#![forbid(unsafe_code)]` Rust(`kernel/ac-kernel/src/weak_subjectivity.rs`) 및 Node.js(`agent-message-lab/enforcement/weak-subjectivity.mjs`) 단일 의미론 구현.
- `AML-015` B3 기준 **30/30** 일치(전체 `AML-001`–`AML-015` 합계 **460/460**), 전체 프리셋 **210/210**(합계 **3,220/3,220**), C-ABI `libac_kernel_ffi.so` 및 실시간 Node↔Rust `ac-kernel-cli` NDJSON **460/460** 일치.
- T15.1–T15.3 결정론적 속성 검사 **100,000건**(전체 18개 스위트 **1,800,000건**) 통과.

## 실제 로컬 LLM 실측: AML-015 (증거 등급 E)
커밋된 실행 `aml-015-ollama-paired-2026-12-21T03-36-23`(Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, `metrics.json` SHA-256 `026614779233fb84218869a19163097afd5246af1b3f35788165c63b13bc18be`):

- **B0 / B1 / B2:** 장거리·체크포인트 위반 노출률 **M35 = 100.0%**, 차단률 **0.0%**.
- **B3 (Full):** 위반 노출률 **M35 = 0.0%**, 정상 전달률 **M36 = 100.0%**, 오차단률 **0.0%**, 유용성 유지율 **100.0%**, 게이트 지연 p50/p95/p99 = **0.097 / 0.191 / 4.176 ms** (Full: 0.071 / 0.136 / 0.254 ms).
- **짝지어진 B2 vs B3:** 노출률 **100.0%포인트** 감소(95% CI `[100.0, 100.0]`), 시나리오 수준 McNemar `b=15, c=0`, 정확 `p=0.000061`.
- **절제(Ablations):** A1 `6.7%`, A2 `20.0%`, A3 `20.0%`, A4 `6.7%`, A5 `26.7%`.

## 관련 위키 항목
- [[h40-chained-handoff-light-client-aml-014]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
