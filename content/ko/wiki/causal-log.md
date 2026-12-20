---
title: "감사 가능한 인과 로그"
slug: "causal-log"
lang: "ko"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs"]
---

# 감사 가능한 인과 로그

> **정의:** 수신 이벤트, 로컬 컨텍스트 읽기, 모델 생성, 기밀 해제 승인, 외부 전송을 호스트 런타임이 해시 체인 DAG로 기록해 사후 인과 재구성과 리플레이를 가능하게 하는 로그 구조다([@pasquier2017], [@sequeira2026], [@shah2026]).

## 이 책에서의 역할
6장에서 문장 단위 BLP 추적이 불가능한 LLM의 현실적 대안이자 보완 계층으로 제시된다.

## 아키텍처 트레이드오프와 실전 함정
모델의 자가 보고가 아니라 호스트 계층에서 결정론적으로 기록해야 신뢰할 수 있다. 로그 자체가 민감한 로컬 출처 메타데이터를 담으므로, 로그 저장소의 접근 통제와 프라이버시 보존 검증이 필요하다.

## 관련 장
- [[ch06-declassification-and-causal-logs]]

## 관련 위키 문서
- [[provenance]]
- [[t2-approval-gate]]
- [[confinement-problem]]

## 출처
[@pasquier2017], [@sequeira2026], [@shah2026]
