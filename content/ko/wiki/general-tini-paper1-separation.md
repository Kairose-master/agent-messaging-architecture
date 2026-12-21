---
title: "일반 Lean 4 TINI ⇔ 망각 발신자 스케줄 정리 (T1.5) 및 Paper 1/Paper 2 구조 분리"
slug: "general-tini-paper1-separation"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# 일반 Lean 4 TINI ⇔ 망각 발신자 스케줄 정리 (T1.5) 및 Paper 1/Paper 2 구조 분리

> **정의:** `agent-ifc-boundaries` 커밋 `048e84d`에서 추가된 일반 필요충분 정리 **T1.5 (`AC.GeneralTINI`, 증거 등급 L)**와, 상위 4대 보안 학회 투고용 **Paper 1 (12–13쪽)** 및 **Paper 2 / 확장 기술 보고서** 구조 분리 결과를 요약한다.

## 1. 일반 필요충분 정리 `T1.5` (`lean/AC/GeneralTINI.lean`, 등급 L)

기존 유한 4-세계 `decide` 열거를 완전히 배제하고, 임의의 비밀 공간 `S`, 주체 공간 `P`, 페이로드 공간 `M`, 라벨 공간 `L`, 권한 공간 `C`, 허용 정책 `allowed : L → C → Bool`, 그리고 임의 길이 유한 트레이스 `List (RoomStep P L M)`에 대해 **18개 정리**를 기계 검증했다(총 `570`개 정리, `0 sorry`, `0 custom axiom`, `0 decide`, `G3` 통과).

- **일반 필요충분 정리 (`T1_general_tini_iff_oblivious_sender`)**: 페이로드 전용 IFC(`PayloadTINI`) 하에서 발신자 가시 다중 주체 방 TINI(`RoomTINI`)는 허용 메시지의 발신자 스케줄이 비밀 독립적(`ObliviousSenderSchedule`)일 때 **그리고 오직 그 때만** 성립한다.
- **무조건 분해 및 다중 소유자 따름정리**: `T1_general_tini_iff_payload_and_oblivious`, `T1_multi_owner_tini_iff_oblivious_sender`.
- **임의 길이 합성·귀납 보존**: `T1_prefix_extension_preserves_tini`, `T1_high_interleaving_invariant`, `T1_oblivious_scheduler_inductive_tini` (임의 턴 수 `n : Nat` 구조적 귀납).
- **0바이트 비밀 페이로드 반례 존재**: `T1_constant_payload_sender_leak`, `T1_general_counterexample_at_index`.
- **일반 정량적 사후확률 보존 및 엄격 분할**: `T1_oblivious_posterior_equals_prior`(임의 유한 사전분포 `μ`에서 사후=사전), `T1_sender_leak_strict_partition`(동일 페이로드·상이 발신자 시 사후확률 `1` 싱글턴 분할).

## 2. Paper 1 / Paper 2 구조 분리 및 검증된 참고문헌 병합

- **Paper 1 (`paper/manuscript.{ko,en}.md`)**: *Who Speaks Matters* (12–13쪽 목표, KO 415줄 / EN 387줄). 발신자 선택 채널, `T1.5` + 핵심 정리 `T1.1–T6` (L), Rust `ac-kernel` 차등·벤치마크 `p50 = 2.047 μs` (R), 비순환 AML-001 (`dd5587f`) 및 Water-Droplet E1/E2/E3 (`ecfc1b1`) 실측 (E)에 집중.
- **Paper 2 / 확장 기술 보고서 (`paper/extended-technical-report.{ko,en}.md`)**: `H-24~H-55` 연합 에포크·쿼럼 클럭·샤드 압축 확장을 별도 아카이브로 동결.
- **참고문헌 병합 (`paper/references.bib`)**: 원문 검증된 15편(Agenra, Pandey et al., Dineen et al., Chen, Dangol, Kenthapadi 2005, LEANGUARD, Gregory et al. 등)을 중복 없이 병합(총 86편; LLMbda `S57`, SICC `S62`, Kenthapadi 2013 `S63` 유지).
- **CI 게이트**: `G0~G6` 7/7 전부 통과(`agent-ifc-boundaries` `048e84d`).
