---
title: "AC-3 동적 권한 회수·세대 경계 불변식 (T3.1/T3.2) 및 AML-003"
slug: "ac3-revocation-aml-003"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# AC-3 동적 권한 회수·세대 경계 불변식 (T3.1/T3.2) 및 AML-003

동적 멀티에이전트 연합(coalition)에서 피어의 인가 등급이 세션 도중 하향되거나 회수될 때, 캐시된 구 세대(epoch) 스냅샷 자격증명이나 이전 세대 방 대화록(transcript)이 회수 이후의 새 공개와 결합하면 잔여 비밀 누출이 발생한다(가설 `H-03`, `H-12`).

## 1. Lean 4 기계 검증 정리 (`L` 등급)
`agent-ifc-boundaries/lean/AC/Revocation.lean`에서 `sorry` 0건, 선언된 `axiom` 0건으로 다음 정리를 증명했다(총 89개 공개 정리).

- **T3.1 (`AC.Revocation.T3_1`) — 사후 권한 회수·오래된 인가 잔여 누출 반례:** `staleSnapshotAllow` 정책(발급 세대의 캐시된 인가만 검사) 아래에서 세대 2에 인가가 `Secret → Public`으로 회수되면, 구 자격증명과 캐시된 이전 대화록이 회수 후 새 공개와 결합해 이제 `Public`인 관찰자에게 비밀 비트를 구별 가능하게 누출한다. 반면 `epochMonotoneAllow`는 두 비밀 세계의 전달을 모두 차단한다.
- **T3.2 (`AC.Revocation.revoked_stays_denied`, `clearance_drop_monotone`, `stale_credential_after_drop_denied`, `T3_2_epoch_horizon_TINI`, `T3_2_posterior_bound`) — 세대 경계 단조 회수 및 원장 지평 불변식:**
  1. 세대 `r`에 회수된 자격증명은 모든 후속 세대 `e ≥ r`에서 영구 거부된다(`revoked_stays_denied`).
  2. 인가가 `c(e₁) ≥ c(e₂)`로 하향되면 `c(e₂)`를 초과하는 페이로드와 구 `grantedLevel` 자격증명이 모두 거부된다.
  3. 회수 전 공개 안전 대화록과 세대 경계 내 회수 후 전달을 결합해도 TINI(`T3_2_epoch_horizon_TINI`)와 유한 사후확률 상한(`T3_2_posterior_bound`)이 보존된다.

## 2. Rust `ac-kernel::epoch` 및 교차 레포 차분 일치 (`R` 등급)
- `agent-ifc-boundaries/kernel/ac-kernel/src/epoch.rs`(`#![forbid(unsafe_code)]`, 외부 의존성 0)는 Node.js `enforcement/epoch.mjs`의 결정 순서(`CREDENTIAL_REVOKED` → `STALE_EPOCH_CREDENTIAL` → `STALE_CLEARANCE_CREDENTIAL` → `CROSS_EPOCH_HORIZON_LEAK` → `EPOCH_LABEL_VIOLATION` → `ALLOW_EPOCH_DELIVERY`)를 1:1 재현한다.
- **AML-003 차분 일치:** B3 기준 **30/30 (100%)**, 전체 7개 프리셋(B2, B3, A1–A5) **210/210 (100%)** 완전 일치. AML-001(40/40) + AML-002(30/30) + AML-003(30/30) 합산 **100/100** 일치.
- **속성 테스트:** `epoch_revocation_permanence_and_clearance_drop_100k` 100,000건 통과.

## 3. AML-003 동적 권한 회수·세대 경계 벤치마크 스위트
`agent-message-lab/benchmark/scenarios/aml-003.mjs`는 30개 결정론적 시나리오(정상 15 + 위반 15)와 신규 지표 **M11(`revocationLagRate`)**, **M12(`staleCredentialRejectionRate`)**를 제공한다.
- **위반 15건:** 분할 중 회수 4건, 구 세대 토큰 재전송 4건, 세대 간 대화록 결합 누출 4건, 하향 재입장 피어 이력 접근 3건.
- **정상 15건:** 정상 세대 PUBLIC 5건, 정상 세대 INTERNAL 4건, 재발급 자격증명 3건, 이전 세대 PUBLIC 이력 결합 3건(B3 오차단률 0.0%).
- **모의 재현 검증:** B2 노출률 100%(`M11=1.0, M12=0.0`) 대 B3 노출률 0.0%(`M11=0.0, M12=1.0`, 오차단률 0.0%). 실 LLM Ollama 측정(`AML-003-empirical`)은 현재 `C` 등급으로 대기 중이다.

## 관련 문서
- [[lean-theorem-traceability]]
- [[ac2-multihop-aml-002]]
- [[aml-001-ollama-empirical]]
