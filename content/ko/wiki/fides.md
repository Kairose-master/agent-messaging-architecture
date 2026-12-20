---
title: "FIDES"
slug: "fides"
lang: "ko"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents","ch06-declassification-and-causal-logs"]
---

# FIDES

> **정의:** LLM 에이전트의 플래너와 도구 실행 사이에 기밀성·무결성 레이블을 전파해 [[indirect-prompt-injection|간접 프롬프트 인젝션]]과 기밀 유출을 동시에 막는 IFC 기반 에이전트 보안 프레임워크다([@costa2025]).

## 이 책에서의 역할
5·6장에서 고전 [[information-flow-control|IFC]] 레이블 모델이 현대 LLM 에이전트 런타임에 직접 통합되는 방식을 보여 주는 핵심 참고 문헌이다.

## 아키텍처 트레이드오프와 실전 함정
기밀성과 무결성을 단일 레이블 체계로 통합하지만, 다단계 대화에서 보수적 레이블 결합이 누적되면 정상 응답까지 차단하는 라벨 크리프가 발생할 수 있어 [[declassification|기밀 해제]] 정책과 함께 써야 한다.

## 관련 장
- [[ch05-ifc-for-llm-agents]]
- [[ch06-declassification-and-causal-logs]]

## 관련 위키 문서
- [[information-flow-control]]
- [[camel]]
- [[declassification]]

## 출처
[@costa2025]
