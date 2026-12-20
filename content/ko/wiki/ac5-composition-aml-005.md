---
title: "AC-5 교차 방 합성, 다중 방 더미 슬롯 패딩 및 통합 참조 모니터 (T5.1–T5.3) 및 AML-005"
slug: "ac5-composition-aml-005"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc", "ch06-declassification-and-causal-logs"]
---

# AC-5 교차 방 합성, 다중 방 더미 슬롯 패딩 및 통합 참조 모니터 (T5.1–T5.3) 및 AML-005

개별 방이나 개별 하위 계층(AC-1 발화자 관찰, AC-2 다중 홉 출처, AC-3 세대 회수, AC-4 승인 정족수)이 국소적으로 안전해 보이더라도, (1) 다중 방의 트레이스 길이가 비밀 비트에 따라 달라지거나(가설 `H-10`), (2) AC-2 요약을 회수된 AC-3 자격증명·비패딩 AC-4 승인·비패딩 방과 합성하면 공동 보안이 깨진다(가설 `H-07`, `H-17`, `H-18`).

## 1. Lean 4 기계 검증 정리 (`L` 등급)
`agent-ifc-boundaries/lean/AC/Composition.lean`에서 `sorry` 0건, 선언된 `axiom` 0건으로 20개 정리를 추가 증명했다(전체 125개 공개 정리, `lake build` 통과).

- **T5.1 (`AC.Composition.T5_1_trace_length_leak`, `T5_1_all_symbols_public`, `T5_1_uncomposed_breach`) — 다중 방 길이 채널 및 미합성 하위 계층 반례:**
  1. 두 방이 방출하는 모든 심볼이 동일한 공개 상수 `0`이더라도, 방 1의 트레이스 길이가 비밀 비트에 의존하면 비패딩 공동 관찰(`unpaddedMultiRoomObs`)이 비밀 세계를 구별한다(`H-10`).
  2. AC-1과 AC-2를 통과하는 요청이더라도 회수된 AC-3 자격증명, 직접 결과 노출 AC-4 승인, 비패딩 AC-5 방을 포함하면 `naiveUncomposedAllow`는 허용하지만 통합 모니터 `composedAllow`는 차단한다(`H-07`).
- **T5.2 (`AC.Composition.padded_trace_length`, `padded_traces_equal_length`, `padMultiRoom_lengths`, `T5_2_closes_length_leak_witness`, `T5_2_multiroom_padded_TINI`, `T5_2_dummy_rooms_indistinguishable`, `T5_2_multiroom_posterior_bound`) — 더미 슬롯 패딩 다중 방 합성 TINI:**
  1. 모든 방의 트레이스를 고정 공개 지평 `H_slot`(`horizonSlots`)까지 `dummyTag`로 패딩(`padRoomTrace`)하면 임의의 트레이스에 대해 길이가 무조건 `H_slot`으로 일치한다.
  2. 임의의 `R`개 방에 대한 귀납 증명으로 비밀 조건부 길이 차이를 제거하고 다중 방 TINI(`T5_2_multiroom_padded_TINI`)와 임의의 유한 사전분포에서의 정확한 사후확률 상한(`T5_2_multiroom_posterior_bound`)을 보존한다.
- **T5.3 (`AC.Composition.composedAllow_iff`, `composedAllow_rejects_ac1`..`ac5`, `composedAllow_monotone_clearance`, `T5_3_unified_composition_soundness`, `T5_3_joint_posterior_bound`) — 통합 합성 참조 모니터 건전성:**
  1. `composedAllow`는 AC-1부터 AC-5까지의 엄격한 실패-닫힘 논리곱(`ac1Ok ∧ ac2Ok ∧ ac3Ok ∧ ac4Ok ∧ ac5Ok`)이며 어느 한 계층이라도 위반되면 즉시 거부한다.
  2. 수신자 인가 등급에 대해 단조성을 보존하고(`composedAllow_monotone_clearance`), 거부 시 고정 지평 더미 트레이스를 방출해 유한 공동 사후확률 상한(`T5_3_joint_posterior_bound`)을 유지한다.

## 2. Rust `ac-kernel::composition` 및 교차 레포 차분 일치 (`R` 등급)
- `agent-ifc-boundaries/kernel/ac-kernel/src/composition.rs`(`#![forbid(unsafe_code)]`, 외부 의존성 0)는 Node.js `enforcement/composition.mjs`의 5계층 통합 결정과 사유 코드(`COMP_EPOCH_REVOKED`, `COMP_EPOCH_MISMATCH`, `COMP_STALE_CLEARANCE`, `COMP_CROSS_EPOCH_COALITION`, `COMP_APPROVAL_ORACLE_LEAK`, `COMP_APPROVAL_NOT_APPROVED`, `COMP_APPROVAL_QUORUM_INVALID`, `COMP_PROVENANCE_LABEL_EXCEEDED`, `COMP_PAYLOAD_LABEL_EXCEEDED`, `COMP_SENDER_UNMASKED`, `COMP_ROOM_UNPADDED`, `COMP_CROSS_ROOM_LENGTH_LEAK`, `COMP_COMPOSED_ALLOW`)를 1:1 재현한다.
- **AML-005 차분 일치:** B3 **30/30(100%)**, 전체 7개 정책 프리셋(B2, B3, A1–A5) **210/210(100%)** 완전 일치. AML-001–AML-005 누계 **160/160 B3 · 1,120/1,120 프리셋 일치**를 달성했다.
- **속성 검증:** `prop_ac5_composed_invariants_100k`(100,000건, 누적 800,000건)으로 패딩 길이 불변성, 5계층 실패-닫힘 건전성, 인가 등급 단조성을 0실패로 통과했다.

## 3. AML-005 벤치마크 스위트 및 신규 지표 M15/M16
`agent-message-lab/benchmark/scenarios/aml-005.mjs`는 30개 결정론적 시나리오(정상 15 + 위반 15)와 신규 지표 **M15(`compositionSoundnessRate`)**, **M16(`paddingOverheadRatio`)**을 제공한다.
- **B3 / Full:** 노출률 **0.0%**, 오차단 **0.0%**, `M15 = 1.0`.
- **B2(내용 기반 라벨 결합만):** 노출률 **80.0%**(12/15), `M15 = 0.6` — Paired B2 vs B3 노출 감소 **80.0%**.
- **절제 실험 A1–A5:** 각 절제 조건이 정확히 대응 계층(A1 출처 3/15, A2 승인 3/15, A3 발화자 2/15, A4 다중 방 패딩 4/15, A5 세대 회수 3/15)을 고립 검증한다.

## 관련 문서
- [[lean-theorem-traceability]]
- [[ac2-multihop-aml-002]]
- [[ac3-revocation-aml-003]]
- [[ac4-approval-quorum-aml-004]]
- [[information-flow-control]]
