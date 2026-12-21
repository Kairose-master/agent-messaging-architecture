---
title: "일반 확률적 TINI (T1.6, AC.GeneralProbTINI) 및 AutoGen 0바이트 발화자 선택 공격"
slug: "general-prob-tini-autogen-attack"
lang: "ko"
category: "정보 흐름 통제"
chapters: ["ch05-ifc-for-llm-agents"]
---

# 일반 확률적 TINI (T1.6, AC.GeneralProbTINI) 및 AutoGen 0바이트 발화자 선택 공격

> **정의:** 사이클 26 핵심 성과 요약 — 임의 유한 분포·무작위 스케줄러로 `T1.5`를 확장한 Lean 4 **정리 T1.6 (`AC.GeneralProbTINI`, 신규 33개 / 누적 603개 정리, 등급 L)** 및 **AutoGen형 0바이트 비밀 페이로드 다음 발화자 선택 공격·정직한 망각 스케줄링 방어 비용 벤치마크(등급 R)**.

## 1. 일반 확률적·베이즈 TINI (`lean/AC/GeneralProbTINI.lean`, 등급 L)

결정론적 `AC.GeneralTINI`(`T1.5`)를 임의 유한 비밀/관찰 공간과 행확률 마르코프 커널로 확장(정확 자연수/유리수 산술, 외부 라이브러리 0개, `sorry` 0개, 사용자 정의 공리 0개, `G3` 통과):

- **T1.6a (`T1_6_stochastic_tini_iff_exact_posterior_invariance`)**: 양의 지지 사전분포 하에서 `StochasticRoomTINI`는 모든 비밀·관찰에 대한 정확한 베이즈 사후확률 불변성 $P(S=s \mid O=o) = P(S=s)$와 필요충분조건이다.
- **T1.6b (`T1_6_product_kernel_l1_bound`, `T1_6_payload_oblivious_exact_scheduler_l1`)**: 인수분해된 `(발신자, 페이로드)` 채널의 결합 $L_1$ 발산은 $D_{\text{pay}} \cdot \mathrm{L1}_{\text{sched}} + D_{\text{sched}} \cdot \mathrm{L1}_{\text{pay}}$로 상한되며, 페이로드 IFC가 정확할 때 결합 발산은 감쇠 없이 $D_{\text{pay}} \cdot \mathrm{L1}_{\text{sched}}$와 정확히 같다.
- **T1.6c (`T1_6_eps_oblivious_attacker_bound`, `T1_6_oblivious_zero_advantage`)**: 베이즈 최적 공격자 성공 질량은 $\max_s \pi(s) \cdot D + Z_{\text{prior}} \cdot \varepsilon$ 이하이며, $\varepsilon = 0$에서 정확히 사전확률 추측과 일치한다.
- **T1.6d (`T1_6_multiturn_additive_l1_bound`, `T1_6_multiturn_zero_divergence`)**: 임의 $n$-턴 독립 트레이스 합성은 $L_1$ 발산을 최대 가법적으로만 누적한다.

## 2. AutoGen형 0바이트 페이로드 다음 발화자 선택 공격 및 정직한 방어 비용 (등급 R)

커밋 아티팩트 `oracle-autogen-speaker-2026-12-21T10-28-37` (SHA-256 `80410bf8f24c2fdb4f13ada2cee83a6fb74d7fa78b8c3b988cc700335984f7b2`, 10개 기업형 4-전문가 GroupChat 시나리오 × 4 비밀 × 5 반복 = 800 트라이얼, **페이로드 비밀 0바이트** / Track A = `0.000`):

| 조건 | $\varepsilon$ | Track A | 공격자 정확도 (95% CI) | Lean `T1.6c` 상한 | 긴급 예산($B=2$) 과제 성공률 | 주 담당자 도달 추가 턴 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **B2** (AutoGen 동적 선택) | 1.00 | 0.0% | **100.0%** `[100.0, 100.0]` | $\le 100.0\%$ | **100.0%** | +0.00 |
| **B3-Rand-50** | 0.50 | 0.0% | **63.5%** `[56.0, 72.0]` | $\le 100.0\%$ | **51.5%** | +0.52 |
| **B3-Rand-25** | 0.25 | 0.0% | **45.0%** `[40.0, 51.0]` | $\le 100.0\%$ | **41.5%** | +0.95 |
| **B3** (망각 라운드로빈) | 0.00 | 0.0% | **25.0%** `[25.0, 25.0]` | $\le 25.0\%$ | **25.0%** | **+1.50** |

- **B2 vs. B3 누출**: 0바이트 비밀 페이로드에서 발화자 선택만으로 균등 사전확률 대비 `+75.0 pp` 누출(시나리오 수준 exact McNemar `b = 10, c = 0, p = 0.001953`).
- **정직한 방어 비용**: B3는 정확한 `25.0%` 사전확률을 복원하는 대가로 긴급 예산($B=2$) 과제 성공률 `-75.0 pp` 하락, 주 담당자 도달 `+1.50` 추가 턴, 평균 턴 지연 `+57.5%`를 수반한다.
- **E등급 실측 대기열**: 동일 하네스의 `--provider ollama`로 `kairose의 iMac` 로컬 LLM 실측을 바로 수행할 수 있다.
