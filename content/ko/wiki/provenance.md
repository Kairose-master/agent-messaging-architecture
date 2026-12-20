---
title: "출처 추적"
slug: "provenance"
lang: "ko"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs"]
---

# 출처 추적

> **정의:** 데이터와 실행 결과가 어떤 원본 입력, 변환, 주체, 승인 단계를 거쳐 생성되었는지를 방향성 비순환 그래프(DAG)로 추적·기록하는 메커니즘이다([@pasquier2017], [@sequeira2026]).

## 이 책에서의 역할
2장의 요약본 회귀(원본 근거 소실)와 6장의 사후 감사·반사실적 리플레이([@shah2026])를 잇는 공통 기반이다.

## 아키텍처 트레이드오프와 실전 함정
전 시스템 출처 캡처(CamFlow)는 높은 무결성을 주지만 저장소와 그래프 탐색 비용이 커진다. 에이전트 게이트웨이에서는 컨텍스트 윈도우 슬라이스 해시 단위로 캡처 입도를 조절하는 것이 실용적이다.

## 동반 연구
동반 연구는 서명된 자기 보고가 그 진술을 누가 남겼는지만 증명한다고 강조하며, 따로 보면 안전한 발신자 관찰과 본문 관찰이 함께 비밀을 드러낼 수 있으므로 어떤 실행 기록을 한 관찰로 묶어야 하는지 묻는다([@ifcboundaries_v3], [@messagelab_novelty]).

## 관련 장
- [[ch06-declassification-and-causal-logs]]

## 관련 위키 문서
- [[causal-log]]
- [[model-collapse]]
- [[t2-approval-gate]]

## 출처
[@pasquier2017], [@sequeira2026], [@shah2026], [@ifcboundaries_v3], [@messagelab_novelty]
