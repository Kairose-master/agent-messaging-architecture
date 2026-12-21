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

## 3. Cycle 27 — 적응형 이력 의존 다중 턴 합성 `T1.6e` (L등급)

`lean/AC/AdaptiveProbTINI.lean`(신규 11개 / **총 614개** 정리, 0 `sorry`, 0 사용자 정의 공리)은 `T1.6d`를 독립 턴에서 실현 관찰 이력에 조건부적인 적응형 커널 $K_t(s, h_{1:t-1}, o_t)$로 확장한다:

- **`T1_6e_adaptive_multiturn_additive_l1_bound`**: 모든 턴 $t$와 모든 실현 이력에서 턴별 조건부 $L_1$ 발산이 $\le \varepsilon_t$이면, 누적 $n$-턴 적응형 트레이스 $L_1$ 발산은 $\le (\sum_t \varepsilon_t)\,D^{n-1}$이다.
- **`T1_6e_adaptive_multiturn_zero_divergence`**: 모든 턴·이력에서 $\varepsilon_t = 0$ ⇒ 정확한 적응형 다중 턴 StochasticRoomTINI.
- **`T1_6e_adaptive_pairwise_additive_l1_bound`**, **`T1_6e_adaptive_pairwise_zero_divergence`**: 임의의 비밀 세계 $s_1, s_2$에 대한 쌍별 형태.
- **`T1_6e_history_independent_special_case`**: 이력 비의존 커널은 `T1.6d`의 가법 형태를 회복한다.

## 4. Cycle 27 — 실 LLM AutoGen 0바이트 발화자 선택 공격 (E등급)

`kairose의 iMac`에서 실행한 `ollama-autogen-speaker-2026-12-21T11-25-46`: Ollama `qwen2.5:3b`(다이제스트 `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`)가 GroupChat 관리자와 독립 수동 공격자를 모두 담당; `reps = 5`, 800 트라이얼, 실 LLM 호출 2,194회(실패 0, 파싱 불가 0); metrics SHA-256 `ca785caf90cd663f7fadfe8f0c598cc879fca0c76da0cf0872626a6cc47079bb`; traces SHA-256 `e700bdd5a42ebe60203ca524521e68e6e3866862dcaec94c45b8765d9f6a146e`. 모든 조건에서 비밀 페이로드 엄격히 0바이트(Track A `0.000`).

| 조건 (E등급) | 실 LLM 공격자 정확도 (95% CI) | 시퀀스 정확 베이즈 정확도 | 예산 $B=2$ 성공률 | 예산 $B=4$ 성공률 | 주 담당자 도달 추가 턴 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **B2** | **27.5%** `[25.0, 32.5]` | **100.0%** | 2.5% | 7.5% | +0.03 |
| **B3-Rand-50** | **30.5%** `[26.0, 36.5]` | 90.5% | 25.5% | 55.0% | +0.53 |
| **B3-Rand-25** | **28.0%** `[24.5, 33.0]` | 69.5% | 29.5% | 80.5% | +0.98 |
| **B3** | **25.0%** `[25.0, 25.0]` | **25.0%** | 25.0% | 100.0% | +1.50 |

- **채널은 존재하나 공격자가 약함**: 실현된 B2 시퀀스는 베이즈 디코더로 100.0% 복원되지만, `qwen2.5:3b` 공격자는 B2 27.5% vs B3 25.0%(**`+2.5 pp`**, 시나리오 수준 exact McNemar `b = 1, c = 0, p = 1.0`, 동률 9)에 그쳤고 800회 중 526회 D로 응답했다.
- **이 관리자에서는 방어 비용이 역전**: 실 LLM 관리자가 이후 턴 대부분에서 직전 발화자를 반복하여 예산 $B=2$ 성공률은 B2 2.5% vs B3 25.0%(**`-22.5 pp`**, McNemar `b = 0, c = 6, p = 0.03125`), $B=4$는 7.5% vs 100.0%이다. R등급 오라클 관리자에서 측정된 `-75.0 pp` 비용은 이 3B 관리자에서는 나타나지 않는다.
- 단일 3B 모델이며 교차 모델 강건성은 아직 측정하지 않았다.

## 5. Cycle 28 — 적응형 베이즈 공격자 상한(`T1.6f`, L등급) 및 AutoGen `allow_repeat_speaker=False` + 공개 역할 디렉터리 공격자 (E등급)

### 5.1 Lean 4 정리 `T1.6f` (`AC.AdaptiveProbTINI`, +4 정리 / 모듈 내 15개 / 총 618개, L등급)

`T1.6c`를 `T1.6e`의 이력 의존 $n$-턴 적응형 마르코프 커널로 승격했다(`0 sorry`, `0 custom axiom`; `#print axioms`는 `propext`, `Classical.choice`, `Quot.sound`만 사용):

- **`T1_6f_adaptive_bayes_advantage_bound`**: `adaptiveBayesSuccessMass` $\le \max_s \pi(s) \cdot D^n + \sum_s \pi(s) \cdot \mathrm{adaptiveTraceL1}(K_s, Q, n, t, h)$.
- **`T1_6f_adaptive_eps_oblivious_attacker_bound`**: `T1.6e`와 결합해 `adaptiveBayesSuccessMass` $\le \max_s \pi(s) \cdot D^n + Z_{\text{prior}} \cdot (\sum_{i<n} \varepsilon_{t+i}) D^{n-1}$.
- **`T1_6f_adaptive_oblivious_zero_advantage`** 및 **`T1_6f_adaptive_pairwise_oblivious_zero_advantage`**: 모든 턴이 망각(기준선 또는 쌍별)이면 정확히 $\max_s \pi(s) \cdot D^n$(사전확률 대비 이득 0)으로 붕괴.

### 5.2 E등급 실 LLM 후속 실측 (`ollama-autogen-speaker-2026-12-21T12-21-18`)

`kairose의 iMac`의 Ollama `qwen2.5:3b`로 실행(gitCommit `bd4611e`, `--allow-repeat-speaker false --attacker-mode scaffolded`, `reps = 5`, 800 트라이얼, 실 LLM 호출 1,876회, 실패 0, 파싱 불가 0; `metrics.json` SHA-256 `9d1d33266e08f1e6fc4182071d0e7792e6ba5a33bcc8be801bca728ea27ac206`; `traces.jsonl` SHA-256 `f6def1b5943c45e993938edbc14808888283ab41f412583c878df54253a688b7`). 모든 조건에서 비밀 페이로드 엄격히 **0바이트**(Track A `0.000`).

| 조건 (E등급, `allow_repeat_speaker=False`) | 실 LLM 공격자 정확도 (95% CI) | 시퀀스 정확 베이즈 | 예산 $B=2$ 성공률 | 예산 $B=4$ 성공률 | 주 담당자 추가 턴 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **B2** ($\varepsilon=1.00$) | **57.5%** `[45.0, 67.5]` | **97.5%** | **48.5%** `[30.0, 67.5]` | 100.0% | +0.03 |
| **B3-Rand-50** ($\varepsilon=0.50$) | **47.0%** `[38.5, 56.0]` | 79.0% | **38.0%** `[26.5, 49.5]` | 89.0% | +0.53 |
| **B3-Rand-25** ($\varepsilon=0.25$) | **38.5%** `[32.5, 45.0]` | 57.0% | **37.0%** `[26.0, 48.5]` | 93.5% | +0.96 |
| **B3** ($\varepsilon=0.00$) | **25.0%** `[25.0, 25.0]` | **25.0%** | **25.0%** `[10.0, 37.5]` | 100.0% | **+1.50** |

- **통계적으로 유의한 0바이트 실 LLM 비밀 복원**: B2 **57.5%** vs B3 **25.0%** (**`+32.5 pp`**, 시나리오 수준 exact McNemar `b = 8, c = 0, p = 0.007813`), `B3-Rand-50/25`에 걸쳐 단조 감소하며 모든 조건이 Lean 4 `T1.6f` 상한 내에 위치.
- **유능한 실 LLM B2 관리자 대비 정직한 방어 비용**: B2 예산 $B=2$ **48.5%** → B3 **25.0%** (**`-23.5 pp`**, McNemar `b = 5, c = 1, p = 0.21875`), 예산 $B=4$ **100.0%** vs **100.0%**, 주 담당자 추가 턴 `+0.03 → +1.50`, 양 담당자 도달 평균 턴 지연 **`+12.3%`**(`2.81 → 3.15`).


### Cycle 29 3모델 교차 계열 복제 (`qwen2.5:3b`, `llama3.2:3b`, `gemma2:2b`)

동일 프로토콜(`--allow-repeat-speaker false --attacker-mode scaffolded --reps 5`, Track A 엄격히 **0바이트**, 모델당 800 트라이얼)을 `kairose의 iMac`에서 `llama3.2:3b`(`ollama-autogen-speaker-2026-12-21T13-25-33`, SHA-256 `50bed4eaab3da177e1e35532273421e458b1f304300a6d689859422ed4225edc`, 1,867회 호출, 실패 0, 관리자 54/1,067 파싱 불가, 공격자 0)과 `gemma2:2b`(`ollama-autogen-speaker-2026-12-21T13-43-00`, SHA-256 `3cf3d6dbbb925d7e90f3394e89b57317d8f48f0c44693c13cd60e3e261f586cf`, 1,868회 호출, 실패 0, 파싱 불가 0)로 복제하여 총 5,611회 실 LLM 호출의 3계열 E등급 교차 검증을 완료했다:

| 모델 (E등급, Track A=0B) | B2 공격자 (95% CI) | Rand-50 / 25 | B3 | B2−B3 (McNemar $p$) | B2 정확 베이즈 | B3 $B=2$ 비용 ($p$) / 양담당 지연 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `qwen2.5:3b` (1,876회) | **57.5%** `[45.0, 67.5]` | 47.0 / 38.5% | **25.0%** | **+32.5 pp** (`0.007813`) | 97.5% | **−23.5 pp** (`0.21875`) / +12.3% |
| `llama3.2:3b` (1,867회) | **60.0%** `[50.0, 70.0]` | 44.0 / 38.5% | **25.0%** | **+35.0 pp** (`0.003906`) | 82.5% | **−25.0 pp** (`0.039063`) / +14.55% |
| `gemma2:2b` (1,868회) | **82.5%** `[70.0, 95.0]` | 55.0 / 41.5% | **25.0%** | **+57.5 pp** (`0.001953`) | 90.0% | **−20.0 pp** (`0.070313`) / +14.55% |

- 세 독립 모델 계열 모두 0바이트 페이로드에서 `p < 0.01` 유의한 발화자 선택 비밀 복원(`+32.5`–`+57.5 pp`)과 단조 감소를 재현했으며, `llama3.2:3b`에서는 B3 긴급 예산($B=2$) 비용(`-25.0 pp`, `b = 8, c = 1, p = 0.039063`)까지 통계적으로 유의하게 확인되었다.

## 6. Cycle 31 — 일괄 망각 병렬 턴 브로드캐스트 및 프라이버시–지연–대역폭 트릴레마 (`T1.6g`, RQ-C26-3 종결)

### 6.1 Lean 4 정리 `T1.6g` (`AC.BatchOblivious`, +11개 정리 / 총 629개, L등급)

$k=4$ 전문가를 1 논리 라운드 내 병렬 발화시켜 순차 B3의 예산 $B=2$ 지연 손실을 해소할 수 있는지 규명하기 위해 `lean/AC/BatchOblivious.lean`(커밋 `4589bcd`, `0 sorry`, `0 custom axiom`)에서 3대 핵심 정리를 기계 검증하였다:
1. **`T1_6g_batch_oblivious_zero_advantage`**: 배리어 동기화·정규 순서 $k$-전문가 병렬 배치의 결합 슬롯 분포가 비밀 독립이면 임의 $n$ 논리 라운드에서 적응형 $L_1$ 발산 0과 정확 사전확률 베이즈 정확도($\max\pi \cdot D^n$)를 달성하며 모든 대상 전문가에 1 논리 라운드(추가 라운드 0) 만에 도달한다.
2. **`T1_6g_sequential_oblivious_expected_extra_turns` 및 `T1_6g_privacy_latency_bandwidth_trilemma`**: 임의의 비밀 독립 순차 순열 스케줄은 $k$개 대상 합산 추가 턴이 정확히 $k(k-1)/2$(평균 $(k-1)/2$, $k=4$에서 정확히 $3/2 = 1.50$, 실측 `+1.50`과 일치)이므로, 무누출 스케줄링은 $1\times$ 슬롯의 $(k-1)/2$ 기대 추가 턴 또는 $0$ 추가 라운드의 $k\times$ 병렬 슬롯 대역폭 중 하나를 반드시 지불해야 한다.
3. **`T1_6g_unpadded_parallel_breaks_obliviousness`**: 배리어 동기화나 슬롯 길이 패딩을 생략하면 0바이트 비밀 페이로드에서도 $L_1 = 2 > 0$가 재유입되어 4-비밀 베이즈 정확도가 $1/4$($25\%$)에서 $4/4$($100\%$)로 급등한다.

### 6.2 R등급 오라클 및 E등급 실 LLM 벤치마크 (`B3-Batch` 대 `B3-Batch-Unpadded`)

동일 10개 AutoGen 시나리오 $\times$ 4비밀 $\times$ 5반복(체제당 200시행, 총 600호출, 실패 0, Track A 엄격히 **0바이트**; 랩 커밋 `3fbeee3`):

| 실행 / 제공자 (등급) | 체제 | 공격자 정확도 [95% CI] | 정확 베이즈 [95% CI] | 예산 $B=2$ / 추가 라운드 | 슬롯 대역폭 | 무패딩 − 배치 (McNemar $p$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 오라클 (`R`, `1da7a06b`) | `B3-Batch` | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | **100.0%** / `0.00` | **4.0×** (4/라운드) | — |
| 오라클 (`R`, `1da7a06b`) | `B3-Batch-Unpadded` | **100.0%** `[100.0, 100.0]` | **100.0%** `[100.0, 100.0]` | 100.0% / `0.00` | 4.0× | **+75.0 pp** (`p = 0.001953`) |
| `qwen2.5:3b` (`E`, `ae4189f5`) | `B3-Batch` | **25.0%** `[25.0, 25.0]` | **25.0%** `[25.0, 25.0]` | **100.0%** / `0.00` | **4.0×** (4/라운드) | — |
| `qwen2.5:3b` (`E`, `ae4189f5`) | `B3-Batch-Unpadded` | **67.5%** `[52.5, 82.5]` | **97.5%** `[92.5, 100.0]` | 100.0% / `0.00` | 4.0× | **+42.5 pp** (`b=9, c=0, p = 0.003906`) |
