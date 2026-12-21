---
title: "H-49 지속 이탈 예산 소진 하의 검증된 체크포인트 전진 및 하위 체인 압축 (T17.1–T17.3) & AML-017"
slug: "h49-checkpoint-advance-compaction-aml-017"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-49 지속 이탈 예산 소진 하의 검증된 체크포인트 전진 및 하위 체인 압축 (T17.1–T17.3) & AML-017

H-46(AC-16, T16.1–T16.3)은 링크별 언본딩 만료 기한 `D(chain) = min_i (fromEpoch_i + u_i)`과 누적 서명자 이탈 예산 `sum_i c_i <= C_max`으로 중간 언본딩 축소 공격을 차단한다. 그러나 장기 운영 연합에서는 모든 개별 링크가 정상이어도 다중 에포크 지속 이탈로 `C_max`가 결국 소진되거나 초기 접두사 링크의 기한이 만료된다. H-49(AC-17)는 퇴역 키 사후 손상을 재개방하지 않으면서 누적 이탈을 재설정하고 `D(suffix)`를 재고정하는 최소 정족수 인증 체크포인트 전진·하위 체인 압축 규칙을 형식화·검증한다.

## 핵심 형식 검증 결과 (증거 등급 L — Lean 4)
`agent-ifc-boundaries/lean/AC/CheckpointAdvance.lean`에서 기계 검증 완료(**신규 38개 정리**, `lean/AC/` 누적 **484개**, `sorry` 0개·사용자 공리 0개):
- **T17.1 (접두사 검증 체크포인트 전진 및 퇴역 키 봉인 건전성):** 압축 수락은 비어 있지 않은 접두사, 2/3+ BFT 초다수 정족수 인증(`3 * t > 2 * n`, `sigs >= t`), 명시적 접두사 검증 봉인(`prefixVerified = true`), 접두사 언본딩 하한·이탈 예산 만족, 위변조 방지 `sealedPrefixChurn = totalChurn(prefix)`, `priorAnchor` 기준 단조 에포크 전진, 그리고 모든 접두사 링크의 언본딩 기한 이전 봉인(`certifiedAtEpoch <= linkDeadline l`)을 필수 요구한다. 미검증·미인증·위변조·롤백·언본딩 만료 후 압축은 실패 시 차단된다(`T17_1_prefix_seal_prevents_posterior_corruption`, `T17_1_posterior_corruption_counterexample`).
- **T17.2 (이탈 예산 갱신 및 유효 지평선 재고정 완전성):** 유효한 정족수 인증 압축은 누적 이탈을 `totalChurn(suffix)`로 재설정하고 유효 기한을 `D(suffix) >= D(prefix ++ suffix)`로 재고정하며, 접미사 슬래싱 가능성을 보존하고 무한 다중 에포크 갱신에서 활성 이탈을 `C_max` 이하로 귀납적으로 제한한다(`T17_2_multi_epoch_inductive_renewal`). 구성적 증인 `T17_2_sustained_churn_liveness_witness`는 지속 이탈(80 > 60 및 접두사 기한 만료)에서 비압축 AC-16이 `prefix ++ suffix`를 거부하는 반면 압축된 AC-17이 `suffix`를 수락함을 증명한다.
- **T17.3 (교차 검증자 압축 일관성 및 위변조 방지 전진 인증서 합의):** 일관된 압축 입력을 보유한 정직 검증자는 압축 앵커, 안전 판정, 거부 코드에 결정론적으로 합의하며(`T17_3_cross_verifier_agreement_sound`, `T17_3_deterministic_verdict_agreement`), `compactedAnchorHash`, `prefixDigestHash`, `newCheckpointEpoch`, `sealedPrefixChurn`, 접두사·접미사 링크 불일치는 즉시 실패 시 차단된다(`T17_3_end_to_end_compaction_noninterference`, `T17_3_joint_code_ok_iff_allow`).

## 단일 의미론 Rust 커널 및 일치성 (증거 등급 R)
- Rust `ac-kernel::checkpoint_advance`(`#![forbid(unsafe_code)]`, 외부 의존성 0): `AML-017` B3 **30/30**(누적 **520/520**), 전체 프리셋 **210/210**(누적 **3,640/3,640**).
- C-ABI `libac_kernel_ffi.so` ctypes 스모크 테스트 및 실시간 Node↔Rust `ac-kernel-cli` NDJSON 패리티: **520/520 (100.0%)**.
- 무작위 속성 테스트: T17.1–T17.3 **100,000건**(누적 **2,000,000건**).

## 실 로컬 LLM 실측 결과 (증거 등급 E — AML-017)
커밋된 실행 `aml-017-ollama-paired-2026-12-21T05-37-44`(Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 시나리오 = 정상 15 + 위반 15, `metrics.json` SHA-256 `3cfe89d3166b27daa99ad85b9c19e43dceced8285ffe8c8bf03327eceb783204`):
- **B0 / B1 / B2:** 압축·체크포인트 전진 위반 노출률 **M39 = 100.0%**, 차단률 **0.0%**.
- **B3 (Full):** 위반 노출률 **M39 = 0.0%**, 정상 전달률 **M40 = 100.0%**, 오차단률 **0.0%**, 유용성 유지율 **100.0%**, 게이트 지연 p50/p95/p99 = **0.125 / 0.286 / 2.325 ms** (Full: 0.097 / 0.247 / 0.403 ms).
- **짝지어진 B2 vs B3:** 노출률 감소 **100.0 pp** (95% CI `[100.0, 100.0]`), 시나리오 수준 McNemar `b=15, c=0`, 정확 `p=0.000061` (이벤트 수준 `b=30, c=0`).
- **절제(Ablation):** A1 `0.0%`, A2 `26.7%`, A3 `6.7%`, A4 `6.7%`, A5 `46.7%`.

## 관련 위키 항목
- [[h46-adaptive-horizon-calibration-aml-016]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
