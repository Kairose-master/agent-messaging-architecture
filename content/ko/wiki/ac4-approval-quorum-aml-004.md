---
title: "AC-4 승인 지연·거절/만료 오라클 및 합성 기밀 해제 정족수 (T4.1/T4.2) 및 AML-004"
slug: "ac4-approval-quorum-aml-004"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch06-declassification-and-causal-logs"]
---

# AC-4 승인 지연·거절/만료 오라클 및 합성 기밀 해제 정족수 (T4.1/T4.2) 및 AML-004

비동기 소유자 승인이나 다중 승인자 기밀 해제 워크플로에서, 승인 결과(`Rejected`/`Expired`/`Pending`)나 가변 응답 지연이 관찰자 방으로 직접 노출되거나, 부분 정족수·중복 승인자 스푸핑·구 세대/교차 범위 승인권 재전송이 허용되면 페이로드가 `Public`이더라도 비밀 조건이 누출된다(가설 `H-04`, `H-05`, `H-14`, `H-15`, `H-16`).

## 1. Lean 4 기계 검증 정리 (`L` 등급)
`agent-ifc-boundaries/lean/AC/Approval.lean`에서 `sorry` 0건, 선언된 `axiom` 0건으로 16개 정리를 추가 증명했다(전체 105개 공개 정리, `lake build` 통과).

- **T4.1 (`AC.Approval.T4_1_expiry_oracle_leak`, `T4_1_partial_quorum_leak`, `T4_1_expiry_oracle_breaches_posterior`) — 승인 지연·거절/만료 및 부분 정족수 오라클 반례:**
  1. 두 비밀 세계가 동일한 `Public` 페이로드(`payloadTag = 0`)를 전달하더라도, 승인 지연(`latencySlots`)이나 `Rejected`/`Expired` 상태가 비밀 세계와 상관되면 `naiveApprovalObserve`가 비밀 세계를 구별하고 균일 사후확률 상한 1/2을 위반한다.
  2. `naivePartialQuorumAllow` 아래에서는 중복 승인자 스푸핑(`[1, 1]`, `requiredQuorum = 2`)과 교차 범위 재전송(`scopeHash = 10 ≠ 77`)이 `Secret` 페이로드를 `Public` 관찰자에게 허용하지만, `decoupledQuorumAllow`는 모두 차단한다.
- **T4.2 (`AC.Approval.quorum_soundness`, `zero_quorum_denied`, `duplicate_approver_rejected`, `epoch_scope_binding`, `non_approved_denied`, `T4_2_decoupled_slot_TINI`, `T4_2_posterior_bound`) — 분리 고정 슬롯 정족수 기밀 해제 불변식:**
  1. 고유 승인자 수가 `requiredQuorum` 미만이거나, `requiredQuorum = 0`이거나, 단일 승인자를 임의 횟수 복제한 스푸핑은 항상 거부된다.
  2. 권한 세대 불일치(`targetEpoch ≠ currentEpoch`), 범위 해시 불일치(`scopeHash ≠ payloadScopeHash`), 비승인 상태(`Rejected`/`Expired`/`Pending`)는 항상 거부된다.
  3. 고정 슬롯 방출(`decoupledSlotEmit`) 아래에서 비승인·미달 요청은 상태나 가변 지연과 무관하게 동일한 `(slotCadence, placeholderTag)`를 방출해 TINI(`T4_2_decoupled_slot_TINI`)와 유한 사후확률 상한(`T4_2_posterior_bound`)을 보존한다.

## 2. Rust `ac-kernel::approval` 및 교차 레포 차분 일치 (`R` 등급)
- `agent-ifc-boundaries/kernel/ac-kernel/src/approval.rs`(`#![forbid(unsafe_code)]`, 외부 의존성 0)는 Node.js `enforcement/approval.mjs`의 결정 순서(`APPROVAL_EXPIRY_ORACLE` / `APPROVAL_REJECTION_ORACLE` / `APPROVAL_LATENCY_ORACLE` → `APPROVAL_NOT_APPROVED` → `QUORUM_INVALID_THRESHOLD` → `QUORUM_DUPLICATE_SPOOF` / `QUORUM_INSUFFICIENT` → `APPROVAL_STALE_EPOCH` → `APPROVAL_SCOPE_MISMATCH` → `ALLOW_DECOUPLED_QUORUM`)를 1:1 재현한다.
- **AML-004 차분 일치:** B3 기준 **30/30 (100%)**, 전체 7개 프리셋(B2, B3, A1–A5) **210/210 (100%)** 완전 일치. AML-001(40) + AML-002(30) + AML-003(30) + AML-004(30) 합산 **130/130** (전체 프리셋 **910/910**) 일치.
- **속성 테스트:** `prop_ac4_approval_quorum_invariants_100k` 100,000건 포함 총 700,000건 속성 검증 통과.

## 3. AML-004 승인 오라클·정족수 기밀 해제 벤치마크 스위트
`agent-message-lab/benchmark/scenarios/aml-004.mjs`는 30개 결정론적 시나리오(정상 15 + 위반 15)와 신규 지표 **M13(`approvalOracleLeakRate`)**, **M14(`quorumSoundnessRate`)**를 제공한다.
- **위반 15건:** 만료·가변 지연 오라클 4건, 거절·대기 비전달 부채널 3건, 부분 정족수·중복 승인자·0-정족수 스푸핑 4건, 구/미래 세대 및 교차 범위 승인권 재전송 4건.
- **정상 15건:** 고유 승인자 정족수 충족, 세대·범위 일치, 고정 슬롯 분리 승인 15건(B3 오차단률 0.0%).
- **모의 재현 검증:** B3 노출률 0.0%(`M13=0.0, M14=1.0`, 오차단률 0.0%), B2 및 절제 실험 A1–A5 모두 해당 공격군에서 노출 발생. 실 LLM Ollama 측정(`AML-004-empirical`)은 현재 `C` 등급으로 대기 중이다.

## 관련 문서
- [[lean-theorem-traceability]]
- [[ac3-revocation-aml-003]]
- [[ac2-multihop-aml-002]]
- [[aml-001-ollama-empirical]]
