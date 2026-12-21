---
title: "H-55 전이적 다중 샤드 브리지 경로 및 k-샤드 공동 봉인 합성 (T19.1–T19.3) & AML-019"
slug: "h55-transitive-shard-bridge-aml-019"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-55 전이적 다중 샤드 브리지 경로 및 k-샤드 공동 봉인 합성 (T19.1–T19.3) & AML-019

H-52(AC-18, T18.1–T18.3)는 하나의 브리지 영수증과 하나의 공동 봉인으로 정확히 두 샤드를 결합한다. `k > 2`개 샤드 연합에서는 출처가 전이적 브리지 경로 `S_0 -> S_1 -> ... -> S_{k-1}`를 따라 전달되며, 중간 샤드가 재압축된 뒤 `S_0`에서 퇴역한 서명자의 출처를 중계할 수 있고, 쌍별 공동 기한은 경로를 따라 그대로 합성되지 않는다. 특히 양 끝 샤드의 기한만 검사하면 중간 샤드가 만료된 경로를 놓칠 수 있다. H-55(AC-19)는 `k(k-1)/2`개의 모든 쌍 봉인 없이 `k-1`개의 인접 홉과 하나의 귀납적 경로 봉인으로 경로 공동 기한을 모든 샤드별 언본딩 기한의 최솟값으로 유지하는 최소 전이적 합성 규칙을 형식화·검증한다.

AC-19 규칙은 다음을 모두 만족할 때만 경로를 수락한다: 경로가 올바른 구조임(`k >= 2`, 홉 `k-1`개, `sealedShardCount = k`); 샤드 식별자가 쌍별로 서로 다름; 모든 샤드의 AC-17 전진이 각 샤드 고유 하한 아래 수락됨; 모든 홉이 라벨 일관성·검증·2/3+ 정족수 인증·비동치성·비슬래싱 조건을 만족함; 각 홉이 인접 샤드 식별자와 두 압축 앵커를 결속함; 홉 `i`가 홉 `i-1`이 끝난 샤드에서 시작하고 그 다이제스트를 그대로 중계함; 경로 봉인이 귀납적 다이제스트 접기 `d_i = 31*d_{i-1} + hop_i.digest`와 모든 샤드 하한을 커밋함; 출처가 `S_0`에서 유효하고 모든 홉이 같은 출처 에포크를 중계함; 경로 봉인이 모든 샤드 봉인·홉 발행 이후이면서 `currentEpoch` 이하임; `pathSealEpoch <= D_path`(귀납적 누산기 `acc_0 = originEpoch + floor_0`, `acc_i = min(acc_{i-1}, anchor_i + floor_i)`); 임의 홉의 퇴역 서명자는 퇴역 이전에 발행했고 출발 샤드의 `retiredAt + floor` 이내에 봉인됨.

## 핵심 형식 검증 결과 (증거 등급 L — Lean 4)
`agent-ifc-boundaries/lean/AC/TransitiveShardBridge.lean`에서 기계 검증 완료(**신규 36개 정리**, `lean/AC/` 누적 **552개**, `sorry` 0개·사용자 공리 0개):
- **T19.1 (귀납적 k-샤드 경로 공동 기한 건전성 및 퇴역 키 비부패성):** 수락은 위 조건 전체를 함의한다(`T19_1_path_joint_deadline_soundness`). 누산기는 모든 샤드별 기한의 최솟값과 같고(`T19_1_path_deadline_le_every_shard_deadline`, `T19_1_path_deadline_attained`), 수락된 경로의 봉인은 모든 샤드 기한 이내이다. 임의 홉의 퇴역 서명자는 퇴역 이전 발행과 언본딩 창 이내 봉인을 만족해야 한다(`T19_1_retired_hop_signer_non_corruptibility`). `T19_1_endpoint_only_deadline_blindness_counterexample`는 중간 샤드 기한 4, 양 끝점 기준 최솟값 7, 경로 봉인 5인 경우 끝점 기준 검사는 통과시키지만 AC-19는 `.pathJointUnbondingDeadlineExceeded`로 거부함을 보인다.
- **T19.2 (교차 검증자 전이 경로 비간섭 및 부분 경로 연결 결합법칙):** 비어 있지 않은 기한 리스트에 대해 `minList (xs ++ ys) = min (minList xs) (minList ys)`(`T19_2_subpath_concatenation_associativity`)이고 연결은 결합적이다(`T19_2_concatenation_assoc`). 동일 경로 뷰의 검증자는 같은 판정을 내며, 불일치 뷰는 실패 시 차단되고, 공동 수락은 뷰 일치를 함의한다. 끊어진 홉 연쇄와 마지막 홉 다이제스트만 커밋한 비귀납적 봉인은 거부된다.
- **T19.3 (절제 분리 A1..A5):** A1–A5 중 어느 하나를 제거해도 B3가 거부하는 위조가 허용된다(`T19_3_each_ablation_admits_forgery`). `k >= 4`이면 인접 홉 `k-1`개는 모든 쌍 봉인 `k(k-1)/2`개보다 적다(`T19_3_linear_composition_beats_all_pairs`).

## 단일 의미론 Rust 커널 및 일치성 (증거 등급 R)
- Rust `ac-kernel::transitive_shard_bridge`(`#![forbid(unsafe_code)]`, 외부 의존성 0): `AML-019` B3 **30/30**(누적 **580/580**), 전체 프리셋 **210/210**(누적 **4,060/4,060**).
- C-ABI `libac_kernel_ffi.so` ctypes 스모크 테스트 및 실시간 Node↔Rust `ac-kernel-cli` NDJSON 패리티: **580/580 (100.0%)**.
- 무작위 속성 테스트: T19.1–T19.3 **100,000건**(2–7개 샤드 경로, 누적 **2,200,000건**).

## 실 로컬 LLM 실측 결과 (증거 등급 E — AML-019)
커밋된 실행 `aml-019-ollama-paired-2026-12-21T07-32-18`(kairose의 iMac 로컬 Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 시나리오 = 정상 15 + 위반 15, `metrics.json` SHA-256 `ac2554d82d97d982f0ad88323dcca2009ea2f6b1875890a0a50c7076d9202e6a`):
- **B0 / B1 / B2:** 전이적 브리지 위반 노출률 **M43 = 100.0%**, 차단률 **M44 = 0.0%**.
- **B3 (Full):** 위반 노출률 **M43 = 0.0%**, 차단률 **M44 = 100.0%**, CleanOK **100.0%**, 오차단률 **0.0%**, 유용성 유지율 **100.0%**, 게이트 지연 p50/p95/p99 = **0.438 / 1.147 / 3.778 ms**.
- **짝지어진 B2 vs B3:** 노출률 감소 **100.0 pp** (95% CI `[100.0, 100.0]`), 시나리오 수준 McNemar `b=15, c=0`, 정확 `p=0.000061` (이벤트 수준 `b=30, c=0`).
- **절제(Ablation):** A1 `0.0%`, A2 `26.7%`, A3 `13.3%`, A4 `13.3%`, A5 `46.7%`. 에포크·신선도, 경로 기한 및 퇴역 키 봉인을 끈 A5가 가장 민감하다. A1 절제 분리 자체는 Lean 반례 `T19_3_ablation_A1_separation`로 증명되며, AML-019 스위트에는 라벨 불일치 위반이 포함되지 않아 실측 A1 노출은 0.0%이다.

## 관련 위키 항목
- [[h52-multi-shard-compaction-aml-018]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
