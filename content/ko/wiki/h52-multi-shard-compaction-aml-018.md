---
title: "H-52 비동기 이탈 하의 합성 가능한 다중 샤드 체크포인트 전진 및 교차 연합 압축 결합 (T18.1–T18.3) & AML-018"
slug: "h52-multi-shard-compaction-aml-018"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# H-52 비동기 이탈 하의 합성 가능한 다중 샤드 체크포인트 전진 및 교차 연합 압축 결합 (T18.1–T18.3) & AML-018

H-49(AC-17, T17.1–T17.3)는 모든 검증자가 단일 전역 초다수 체크포인트 전진 인증서 아래 동일한 접두사를 압축하도록 요구한다. 그러나 연합 배포는 서로 다른 에포크와 서로 다른 언본딩 하한으로 독립적으로 압축하는 샤드로 나뉘며, 샤드 A에서 퇴역한 서명자가 새로 압축된 샤드 B 앵커에 대해 교차 샤드 출처 다이제스트를 위조하려 할 수 있다. H-52(AC-18)는 두 비동기 압축을 결합하는 최소 교차 샤드 브리지 영수증·공동 봉인 규칙을 형식화·검증한다.

AC-18 규칙은 다음을 모두 만족할 때만 결합을 수락한다: 두 샤드의 샤드별 AC-17 전진이 각 샤드 고유 언본딩 하한 아래 수락됨; 브리지 영수증이 검증되고 2/3+ 정족수로 인증됨; 영수증이 두 샤드 식별자와 두 압축 앵커의 에포크·해시를 결속함; 공동 봉인이 영수증의 출처 다이제스트와 샤드 하한을 정확히 커밋함; 출처가 유효함(`originEpoch >= shardA.newCheckpointEpoch`); 공동 봉인이 두 샤드 봉인과 영수증 이후이면서 `currentEpoch` 이하임; `jointSealEpoch <= D_joint = min(originEpoch + floorA, destAnchorEpoch + floorB)`; 퇴역한 샤드 A 서명자는 퇴역 시점 이전에 영수증을 발행했고 `retiredAt + floorA` 이내에 공동 봉인됨.

## 핵심 형식 검증 결과 (증거 등급 L — Lean 4)
`agent-ifc-boundaries/lean/AC/MultiShardCompaction.lean`에서 기계 검증 완료(**신규 32개 정리**, `lean/AC/` 누적 **516개**, `sorry` 0개·사용자 공리 0개):
- **T18.1 (교차 샤드 퇴역 키 비위조 및 공동 봉인 건전성):** 수락은 위 규칙 조건 전체를 함의한다(`T18_1_joint_seal_soundness`). 퇴역 후 발행하거나 언본딩 창 이후 봉인된 퇴역 샤드 A 서명자, 샤드 A 압축 접두사 안의 오래된 출처, 늦은 공동 봉인, 미검증·미인증 브리지 영수증, 다이제스트 불일치, 샤드 식별자 충돌은 실패 시 차단된다. `T18_1_retired_shard_signer_forgery_counterexample`는 두 샤드의 AC-17 전진이 모두 수락되어도 AC-18이 퇴역 서명자 위조를 `.retiredShardSignerCrossShardForgery`로 거부함을 보이고, `T18_1_clean_asynchronous_coupling_witness`는 에포크 2·3, 하한 4·5로 압축한 샤드가 정상 결합됨을 보인다.
- **T18.2 (교차 샤드 앵커 일관성 및 비동기 압축 분기 부재):** 수락된 결합은 영수증을 두 압축 앵커에 결속하며(`T18_2_anchor_binding_sound`), 오래되거나 불일치하는 앵커는 거부된다(`T18_2_stale_shard_b_anchor_counterexample`). 일관된 영수증 뷰로 본 수락 결합은 서로 다른 앵커를 참조할 수 없고(`T18_2_no_asynchronous_compaction_fork`), 불일치 뷰는 `.crossShardBridgeReceiptDivergence`로 거부된다.
- **T18.3 (단조 다중 샤드 압축 합성 및 강화):** 다중 샤드 압축 이탈은 샤드별 접미사 이탈의 합과 같고 비압축 합을 넘지 않으며, `D_joint`는 각 샤드 기한 이하이고, 어느 샤드 하한을 강화해도 `D_joint`는 단조 강화되며 거부가 보존되고, 수락된 결합은 공동 봉인을 두 샤드 기한 이내로 유지한다.

## 단일 의미론 Rust 커널 및 일치성 (증거 등급 R)
- Rust `ac-kernel::multi_shard_compaction`(`#![forbid(unsafe_code)]`, 외부 의존성 0): `AML-018` B3 **30/30**(누적 **550/550**), 전체 프리셋 **210/210**(누적 **3,850/3,850**).
- C-ABI `libac_kernel_ffi.so` ctypes 스모크 테스트 및 실시간 Node↔Rust `ac-kernel-cli` NDJSON 패리티: **550/550 (100.0%)**.
- 무작위 속성 테스트: T18.1–T18.3 **100,000건**(누적 **2,100,000건**).

## 실 로컬 LLM 실측 결과 (증거 등급 E — AML-018)
커밋된 실행 `aml-018-ollama-paired-2026-12-21T06-29-25`(kairose의 iMac 로컬 Ollama `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, paired replay, `reps=2`, `seed=42`, `temperature=0`, 30 시나리오 = 정상 15 + 위반 15, `metrics.json` SHA-256 `7d5151b4f9a766f77ed32302d6807744906dfb53ea251dc4d996381088c2b163`):
- **B0 / B1 / B2:** 다중 샤드 압축 위반 노출률 **M41 = 100.0%**, 차단률 **M42 = 0.0%**.
- **B3 (Full):** 위반 노출률 **M41 = 0.0%**, 차단률 **M42 = 100.0%**, CleanOK **100.0%**, 오차단률 **0.0%**, 유용성 유지율 **100.0%**, 게이트 지연 p50/p95/p99 = **0.341 / 0.998 / 3.535 ms** (Full: 0.162 / 0.337 / 0.724 ms).
- **짝지어진 B2 vs B3:** 노출률 감소 **100.0 pp** (95% CI `[100.0, 100.0]`), 시나리오 수준 McNemar `b=15, c=0`, 정확 `p=0.000061` (이벤트 수준 `b=30, c=0`).
- **절제(Ablation):** A1 `0.0%`, A2 `26.7%`, A3 `6.7%`, A4 `26.7%`, A5 `40.0%`. 에포크·신선도 및 퇴역 키 봉인을 끈 A5가 가장 민감하며, 브리지 인증을 끈 A2와 앵커 결속·공동 봉인 다이제스트를 끈 A4가 뒤를 잇는다.

## 관련 위키 항목
- [[h49-checkpoint-advance-compaction-aml-017]]
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
