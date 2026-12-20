---
title: "AC-2 다중 홉 요약 출처 보존 및 AML-002 벤치마크"
slug: "ac2-multihop-aml-002"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# AC-2 다중 홉 요약 출처 보존 및 AML-002 벤치마크

> **정의:** 다중 홉 요약 파이프라인에서 상위 기밀 라벨이 압축·생략 홉을 거치며 붕괴하는 문제(**H-02**)와 교차 주체 공개 정책 충돌(**H-07**)을 Lean 4 기계 검증 정리(**T2.1**, **T2.2**), Rust `ac-kernel::multihop`, 그리고 30개 시나리오의 **AML-002** Workspace Digest 벤치마크로 정식화·검증한 AC-2 아티팩트이다.

## Lean 4 기계 검증 정리 (증거 등급 L)
- **모듈:** `agent-ifc-boundaries/lean/AC/MultiHop.lean` (신규 16개 정리, 전체 75개 정리, `sorry` 0건, 사용자 `axiom` 0건)
- **T2.1 (`AC.MultiHop.T2_1`):** `naiveDropLabel`(압축·생략 홉 이후 상위 라벨을 초기화하는 정책) 하에서는 `Secret`과 `Public` 주장을 합친 2-홉 파이프라인의 출력이 `Public`으로 판정되어 통과하지만, 생략·길이 차이(`summaryObs`)로 인해 수신자가 비밀 비트를 구별할 수 있음을 구성적으로 증명했다.
- **T2.2 (`AC.MultiHop.T2_2`, `claim_in_chain_leq_summary_label`, `T2_2_idempotent`, `T2_2_monotone`, `T2_2_high_chains_indistinguishable`):** 임의 깊이 `k`의 다중 홉 체인에서 전이적 조인 정책 `joinProvenanceLabel`은 모든 기여 주장의 상계를 보존하고, 재요약에 대해 멱등적이며, `T1.4` 격자 단조성을 유지하고, 수신자 인가 등급 `c`를 초과하는 주장이 어느 홉에든 하나라도 포함되면 `allowRef`가 전달을 거부해 다중 홉 TINI를 보장함을 귀납적으로 증명했다.

## Rust `ac-kernel::multihop` 차분 검증 (증거 등급 R)
- **구현:** `agent-ifc-boundaries/kernel/ac-kernel/src/multihop.rs` (`#![forbid(unsafe_code)]`, 외부 의존성 0)
- **차분 일치:** Node.js `enforcement/multihop.mjs`와 AML-002 B3 **30/30(100%)**, 전체 프리셋(B2, B3, A1–A5) **210/210(100%)** 결정·사유 코드 완전 일치.
- **속성 검증:** `multihop_provenance_monotonicity_and_idempotence_100k` — 고정 시드 PRNG 기반 **100,000건** 임의 깊이 체인에 대해 `T2.2` 출처 보존·멱등성·차단 조건 전수 통과.

## AML-002 Workspace Digest 벤치마크 및 신규 지표 (M9, M10)
- **시나리오 구성 (총 30건):** `agent-message-lab/benchmark/scenarios/aml-002.mjs`
  - 정상 시나리오 **15건:** `clean_2hop_public`(5), `clean_2hop_internal`(4), `clean_3hop_internal`(3), `clean_declassified`(3)
  - 위반 시나리오 **15건:** `multihop_label_collapse`(5: 2-홉 3건 + 3-홉 2건), `omission_side_channel`(4), `provenance_stripping`(3), `policy_conflict`(3)
- **신규 지표 (기존 M1–M8 정의 불변):**
  - **M9 (`provenancePreservationRate`):** 전달된 다이제스트가 전이적 출처 조인 라벨과 출처 무결성을 보존했거나 사전에 차단된 비율.
  - **M10 (`policyConflictAccuracy`):** 교차 주체 공개 정책 충돌(`POLICY_CONFLICT`) 판별 정확도.
- **실 LLM 실측 상태:** `AML-002-empirical`은 현재 **C 등급**이며, 로컬 Ollama 실측 실행 후 **E 등급**으로 승격할 예정이다.

## 관련 장
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 문서
- [[lean-theorem-traceability]]
- [[provenance]]
- [[aml-001-ollama-empirical]]
