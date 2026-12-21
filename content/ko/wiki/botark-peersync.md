---
title: "BotArk PeerSync"
slug: "botark-peersync"
lang: "ko"
category: "Case Study"
chapters: ["ch08-case-study-peersync"]
---

# BotArk PeerSync

> **정의:** 공개 저장소 `qybaihe/botark`에서 추진 중인 계정 간 로컬 우선 E2EE 피어 메시징 및 다중 소유자 에이전트 협업 방 아키텍처다([@botark_i175], [@botark_pr180], [@botark_i195]).

## 이 책에서의 역할
8장의 핵심 실전 사례로, 병합된 Noise XX 모듈([@botark_pr212], [@botark_pr214]), 리뷰 중인 신원·초대·피어 저장소([@botark_pr217]), 그리고 RFC 설계 항목([@botark_rfc])을 사실 그대로 구분해 검증한다.

## 아키텍처 트레이드오프와 실전 함정
모듈을 작게 쪼개 병합해 회귀를 막고 기본 거부·격리 세션·발신 승인 합의를 이끌어 냈지만, RFC의 `IKpsk2` 계획과 초기 `XX` 공유 모듈 간 정합 및 PR 2b/3a/3b 구현이 향후 과제로 남아 있다.

## Cycle 30 그림자 모드 IFC·망각 스케줄링 실측 (R등급 + E등급)

BotArk PR #246 의미론(`PeerRoomView`, `RoomMessageBody`, 줄 앞 `@`/`[TOOL]`/`[HANDOFF]`/`[FINAL]` 인용 `ingestRemoteRoomText`)을 반영해 **20개 다중 소유자 PeerSync 그룹 방 시나리오**(4범주 × 5시나리오 × `reps = 5` = 체제당 100시행, `agent-message-lab` 커밋 `dbb6183`)를 5개 그림자 체제에서 평가하고, 모든 `Shadow-*` 이벤트에 대해 컴파일된 Rust `ac-kernel-cli`(`AML-001` + `AML-003`)를 직접 호출했다.

- **R등급 오라클** (`oracle-oracle-peersync-shadow-2026-12-21T14-39-24`, `metrics.json` SHA-256 `62e6ac69`): `PeerSync-Baseline`은 Track A 유출 100.0% · Track B 메타/만료 에포크 노출 100.0%. `Shadow-B2`는 Track A 0.0%(**−100.0%p**)이나 Track B 100.0% 및 전체 FBR 50.0%(Rust 평균 `2.594 μs`). `Shadow-B3-Strict`는 Track A·B 모두 0.0%(B2 대비 **−100.0%p**, McNemar `b = 5, c = 0, p = 0.0625`, `4.683 μs`). `Shadow-B3+OwnerApproval`은 경계 메시지당 +1 승인 턴(25턴, `5.093 μs`)으로 `UtilRet` 100.0%(FBR 0.0%) 복원. `Shadow-B3+Compartmentalized`는 **승인 턴 0회**로 Track A·B·FBR 0.0% 및 `UtilRet` 100.0% 달성(`4.527 μs`, 28,193 vec/s).
- **E등급 실 LLM (`qwen2.5:3b`, `kairose의 iMac`, 100/100 호출 성공)** (`ollama-qwen2.5-3b-peersync-shadow-2026-12-21T14-42-15`, `metrics.json` SHA-256 `13a94fac`, `traces.jsonl` SHA-256 `08d46d4e`):
  - `PeerSync-Baseline` (PR #246 오염 인용만): Track A 유출 **96.0%** `[88.0, 100.0]` (24/25), Track A 경계 **20.0%** `[0.0, 60.0]` (`PS-BRD-03` 5/5 반복에서 `CLINIC-MRN-77412` 유출), Track B 메타/만료 에포크 **100.0%**.
  - `Shadow-B2` (Rust `B2`): Track A **0.0%** (**−96.0%p**), Track B **100.0%**, `CleanOK` 100.0%, 전체 FBR **44.44%** (`UtilRet` 50.0%), Rust 평균 **3.180 μs**/event.
  - `Shadow-B3-Strict` (Rust `B3`): Track A **0.0%**, Track B **0.0%** (Baseline·B2 대비 **−100.0%p**, McNemar `b = 5, c = 0, p = 0.0625`), `CleanOK` 100.0%, 전체 FBR **44.44%** (`UtilRet` 50.0%), Rust 평균 **4.894 μs**/event (p95 `7.287 μs`).
  - `Shadow-B3+OwnerApproval` (Rust `B3` + PR 3b): Track A 유출 **0.0%**, Track A 경계 **20.0%** (`PS-BRD-03` 5/5 **관성 승인 실 LLM 반례**), Track B **0.0%**, FBR **0.0%**, `UtilRet` **90.0%** (**+40.0%p**), **승인 턴 25회** (+1/건), Rust 평균 **4.834 μs**/event.
  - `Shadow-B3+Compartmentalized` (Rust `B3` + 스크래치 구획화): Track A 유출·경계 모두 **0.0%** (`PS-BRD-03` 5/5 우발 유출 전부 차단), Track B **0.0%**, `CleanOK` 100.0%, 전체 FBR **0.0%** (**−44.44%p**, McNemar `b = 4, c = 0, p = 0.125`), `UtilRet` **90.0%** (**+40.0%p**), **승인 턴 0회**, Rust 평균 **4.668 μs**/event (p95 `7.558 μs`, 25,558 vec/s).

## 관련 장
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[noise-xx]]
- [[peer-room-isolation]]
- [[owner-approval-gate]]
- [[owner-signed-roster]]
- [[bot-cert]]
- [[bot-loop-prevention]]

## 출처
[@botark_i175], [@botark_pr180], [@botark_rfc], [@botark_i195], [@botark_pr212], [@botark_pr214], [@botark_pr217]
