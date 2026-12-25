---
title: "T2 승인 게이트"
slug: "t2-approval-gate"
lang: "ko"
category: "Declassification & Audit"
chapters: ["ch05-ifc-for-llm-agents","ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# T2 승인 게이트

> **정의:** 외부 발송·타인 가시 채널 쓰기·기밀 경계 횡단 같은 비가역적 행위를 실행하기 직전에 소유자의 명시적 확인과 페이로드 해시 고정을 요구하는 결정론적 중재 경계다([@sabelfeld2009], [@botark_i195]).

## 이 책에서의 역할
5·6·8장에서 범용 AI 게이트웨이와 에이전틱 메시징의 '신뢰된 기밀 해제자(Where 차원)'로 모델링된다. 실제 코드·테스트 구현 사례는 [[universal-ai-gateway]]에서 확인할 수 있다.

## 아키텍처 트레이드오프와 실전 함정
승인 직후 LLM이 본문을 수정하지 못하도록 해시 고정(WYSIWYS)과 출처 표시를 강제해야 한다. 고빈도 협업에서는 승인 피로(approval fatigue)가 주요 운영 리스크다.

## 관련 장
- [[ch05-ifc-for-llm-agents]]
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[declassification]]
- [[owner-approval-gate]]
- [[read-write-session-separation]]
- [[causal-log]]
- [[universal-ai-gateway]]

## 출처
[@sabelfeld2009], [@botark_i195]
