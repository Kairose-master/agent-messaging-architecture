---
title: "AC-6 확률적 마르코프 커널 데이터 처리 부등식(T6.1–T6.2)과 AML-006"
slug: "ac6-stochastic-dpi-aml-006"
lang: "ko"
category: "정보 흐름 통제"
chapters: ["ch04-classical-ifc", "ch05-ifc-for-llm-agents"]
---

# AC-6 확률적 마르코프 커널 데이터 처리 부등식(T6.1–T6.2)과 AML-006

실제 LLM 에이전트는 온도 샘플링(temperature > 0), 확률적 의역 요약, 노이즈 타이밍 지터 등 결정론적 함수가 아닌 확률적 채널로 중간 관찰을 변환한다. AC-6는 유한 이산 **마르코프 커널(Markov kernel)**을 정확한 자연수 가중치로 정식화하여, 단순 무작위화만으로는 누출을 막을 수 없다는 반례(`T6.1`, 가설 `H-11`, `H-20`)와 다중 홉 확률적 LLM 요약 파이프라인에서 사후확률 상한을 보존하는 **정확한 확률적 마르코프 커널 데이터 처리 부등식(DPI)**(`T6.2`, 가설 `H-19`)을 증명한다.

## 1. Lean 4 기계 검증 정리 (등급 `L`)
`agent-ifc-boundaries/lean/AC/Stochastic.lean`은 `sorry` 0건, 사용자 공리(`axiom`) 0건으로 22개의 신규 정리를 증명했다(`lean/AC/` 전체 147개 정리, `lake build` 통과):

- **T6.1 (`AC.Stochastic.T6_1_stochastic_bias_leak`, `T6_1_nonuniform_prior_amplification`) — 확률적 후처리·노이즈 요약 누출 반례:**
  1. 비밀 비트에 따라 3/4 대 1/4 표현 편향을 갖는 완전 지지(full-support) 행-확률적(`R = 4`) LLM 요약기는 균일 사전분포(1/2)에서 최악 사후확률을 3/4(> 1/2)로 끌어올려, `temperature > 0` 무작위화만으로는 비간섭성이 보장되지 않음을 구성적으로 증명한다.
  2. 비균일 3:1 사전분포에서 6:1 비밀 편향 타이밍 지터 커널(`R = 7`)은 3/4 사후확률 예산을 위반한다(정확 사후확률 18/19 > 3/4).
- **T6.2 (`AC.Stochastic.T6_2_markov_DPI`, `T6_2_oblivious_kernel`, `T6_2_oblivious_preserves_bound`, `T6_2_composed_kernel_DPI`, `composedKernel_rowStochastic`, `pushforward_totalMass_conserved`) — 확률적 마르코프 커널 DPI 및 다중 홉 합성 건전성:**
  1. **마르코프 커널 DPI (`T6_2_markov_DPI`):** 모든 중간 관찰 `x`가 최악 사후확률 상한 `p/q`를 만족하면(`obsSecretMass(x, s) * q ≤ obsMass(x) * p`), 비밀과 독립인 임의의 마르코프 커널 `K : Kernel X Y`로 후처리한 모든 출력 `y`에서도 동일한 상한 `p/q`가 정확히 보존된다.
  2. **무관(Oblivious) 확률 채널 불변성 (`T6_2_oblivious_kernel`):** `K(x, y)`가 입력 `x`와 무관하면 모든 출력 `y`의 사후확률이 사전확률 비율과 정확히 일치한다(베이지안 정보 이득 0).
  3. **다중 홉 커널 합성 (`T6_2_composed_kernel_DPI`):** 비밀 독립 행-확률적 커널의 합성 `K₂ ∘ K₁`은 행-확률성(`R₁ * R₂`), 확률 질량 보존, 최악 사후확률 상한 `p/q`를 다중 홉 LLM 요약 파이프라인 전역에서 보존한다.

## 2. Rust `ac-kernel::stochastic` 및 교차 레포 차분 일치 (등급 `R`)
- `agent-ifc-boundaries/kernel/ac-kernel/src/stochastic.rs`(`#![forbid(unsafe_code)]`, 외부 의존성 0, 정확한 `u128` 정수 연산)는 Node.js `enforcement/stochastic.mjs`(`BigInt`)와 7개 사유 코드 전역에서 1:1 일치한다.
- **AML-006 차분 일치:** B3 기준 **30/30(100%)**, 7개 전체 프리셋(B2, B3, A1–A5) **210/210(100%)** 일치로, 6대 핵심 축(AC-1~AC-6) 누적 **190/190 B3 · 1,330/1,330 프리셋 쌍** 완전 일치를 달성했다.
- **속성 검증:** `prop_ac6_stochastic_dpi_invariants_100k`(100,000건; `ac-kernel` 누적 900,000건) 실패 0건으로 통과.

## 3. AML-006 벤치마크 스위트 및 신규 지표 M17/M18
`agent-message-lab/benchmark/scenarios/aml-006.mjs`는 30개 결정론적 시나리오(정상 15 + 위반 15)와 신규 지표 **M17(`stochasticBoundViolationRate`)**, **M18(`posteriorBudgetHeadroom`)**을 제공한다:
- **B3 / Full:** 노출률 **0.0%**, 오차단 **0.0%**, `M17 = 0.0`, 음이 아닌 `M18` 예산 여유 확보.
- **B2 (내용/라벨 IFC 단독):** 비밀 편향 확률 요약, 다중 홉 확률 예산 위반, 편향 타이밍 지터, 비정규화 누락 채널을 놓쳐 70% 이상 노출 발생.

## 관련 장
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 문서
- [[lean-theorem-traceability]]
- [[ac5-composition-aml-005]]
- [[information-flow-control]]
- [[confinement-problem]]
