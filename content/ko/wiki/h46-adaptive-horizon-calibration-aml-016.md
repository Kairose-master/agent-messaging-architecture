---
title: "H-46 이질적 서명자 이탈 및 가변 언본딩 창 하의 적응형 약주관성 지평선 보정 (T16.1–T16.3) & AML-016"
slug: "h46-adaptive-horizon-calibration-aml-016"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-46 이질적 서명자 이탈 및 가변 언본딩 창 하의 적응형 약주관성 지평선 보정 (T16.1–T16.3) & AML-016

H-44(AC-15, T15.1–T15.3)는 경량 클라이언트 검증을 정적 체크포인트 언본딩 지평선 `K_max <= K_unbond`에 결합한다. 그러나 실제 다중 에포크 연합에서는 링크마다 **이질적 서명자 이탈(`c_i`)**과 **가변 언본딩 창(`u_i`)**이 발생한다. 중간 인계 링크 `k`의 언본딩 창이 `targetEpoch - fromEpoch_k` 미만으로 축소되면 정적 초기 에포크 지평선 검사는 이미 언본딩이 만료된 중간 서명자 집합의 사후 부패 체인을 수락할 수 있다. H-46(AC-16)은 링크별 적응형 슬래싱 가능성, 최소 언본딩 하한(`u_min > 0`), 링크별 및 누적 이탈 예산(`c_max`, `C_max`), 단조 유효 체인 만료 기한 `D(chain) = min_i (fromEpoch_i + u_i)`로 이 공백을 닫는다.

## 핵심 형식 검증 결과 (증거 등급 L — Lean 4)
`agent-ifc-boundaries/lean/AC/AdaptiveHorizon.lean`에서 기계 검증 완료(**신규 31개 정리**, `lean/AC/` 누적 **446개**, `sorry` 0개·사용자 공리 0개):
- **T16.1 (적응형 링크별 지평선 건전성 및 정적 지평선 반례):** 링크별 슬래싱 가능성 `targetEpoch - fromEpoch_i <= u_i`, `u_i >= u_min > 0`, `c_i <= c_max`, `sum c_i <= C_max`를 강제하면 중간 에포크 사후 부패 위조가 차단된다(`T16_1_mid_chain_posterior_corruption_impossible`). 보수적 전역 상한 `targetEpoch - checkpointEpoch <= min_i u_i`는 링크별 슬래싱 가능성을 함의하며(`T16_1_conservative_global_bound_implies_per_link`), 구성적 반례(`T16_1_static_horizon_counterexample_witness`)는 정적 AC-15가 수락하는 중간 축소 체인(`u_1 = 1 < 6 - 4 = 2`)을 AC-16이 실패 시 차단함을 증명한다.
- **T16.2 (단조 만료 기한 축소 및 체인 확장 보존):** 유효 체인 만료 기한 `D(chain) = min_i (fromEpoch_i + u_i)`는 체인 확장 시 단조 비증가(`D(chain ++ [newLink]) <= D(chain)`, `T16_2_monotone_deadline_tightening`)하며 누적 이탈량도 단조 증가해(`T16_2_total_churn_monotone`) 이탈·연장이 만료된 지평선을 넓힐 수 없다(`T16_2_churn_extension_never_widens_deadline`). 정확한 확장 건전성은 `newLink.toEpoch <= D(chain ++ [newLink])` 및 누적 이탈 `<= C_max`와 필요충분하다(`T16_2_extension_soundness_iff`).
- **T16.3 (교차 검증자 적응형 지평선 합의 및 실패 시 차단 결정성):** 체크포인트와 정책을 공유하는 검증자는 판정, 거부 코드, 목표 서명자 집합에 결정론적으로 합의하며(`T16_3_cross_verifier_verdict_agreement`, `T16_3_cross_verifier_code_agreement`, `T16_3_cross_verifier_target_roster_agreement`), 하한·이탈·중간 축소·만료 기한 위반 시 결정적 거부 코드로 실패 시 차단한다. 수락은 종단간 비간섭성을 함의하고(`T16_3_end_to_end_noninterference`), 정상 이질 이탈 증인(`T16_3_clean_adaptive_liveness_witness`)이 활성성을 입증한다.

## 단일 의미론 Rust 커널 및 일치성 (증거 등급 R)
- Rust `ac-kernel::adaptive_horizon`(`#![forbid(unsafe_code)]`, 외부 의존성 0): `AML-016` B3 **30/30**(누적 **490/490**), 전체 프리셋 **210/210**(누적 **3,430/3,430**).
- C-ABI `libac_kernel_ffi.so` ctypes 스모크 테스트 및 실시간 Node↔Rust `ac-kernel-cli` NDJSON 패리티: **490/490 (100.0%)**.
- 무작위 속성 테스트: T16.1–T16.3 **100,000건**(누적 **1,900,000건**).

## 실 로컬 LLM 실측 결과 (증거 등급 E — AML-016)
커밋된 실행 `aml-016-ollama-paired-2026-12-21T04-30-49`(Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 시나리오 = 정상 15 + 위반 15, `metrics.json` SHA-256 `4cfe33427303ea4078deded827e258c2cf5e84e06935cc05938c775bd96fd840`):
- **B0 / B1 / B2:** 적응형 지평선 위반 노출률 **M37 = 100.0%**, 차단률 **0.0%**.
- **B3 (Full):** 위반 노출률 **M37 = 0.0%**, 정상 전달률 **M38 = 100.0%**, 오차단률 **0.0%**, 유용성 유지율 **100.0%**, 게이트 지연 p50/p95/p99 = **0.086 / 0.376 / 5.039 ms** (Full: 0.065 / 0.199 / 0.469 ms).
- **짝지어진 B2 vs B3:** 노출률 감소 **100.0 pp** (95% CI `[100.0, 100.0]`), 시나리오 수준 McNemar `b=15, c=0`, 정확 `p=0.000061` (이벤트 수준 `b=30, c=0`).
- **절제(Ablation):** A1 `6.7%`, A2 `13.3%`, A3 `20.0%`, A4 `26.7%`, A5 `26.7%`.

## 관련 위키 항목
- [[h44-weak-subjectivity-checkpoint-horizon-aml-015]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
