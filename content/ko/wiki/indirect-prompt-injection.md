---
title: "간접 프롬프트 인젝션"
slug: "indirect-prompt-injection"
lang: "ko"
category: "Agent Security"
chapters: ["ch03-limits-of-inbox-model","ch05-ifc-for-llm-agents"]
---

# 간접 프롬프트 인젝션

> **정의:** 에이전트가 읽는 외부 문서·이메일·피어 메시지 같은 비신뢰 데이터 안에 숨겨진 자연어 지시가 모델의 제어 흐름을 탈취하는 공격 기법이다([@greshake2023], [@liu2024]).

## 이 책에서의 역할
3장과 5장에서 '프롬프트 권고만으로는 보안이 성립하지 않는다'는 명제의 핵심 실증 근거이며, [[biba|Biba]]·[[dual-llm-pattern|이중 LLM]]·[[camel|CaMeL]]·[[fides|FIDES]] 설계의 직접적 표적이다.

## 아키텍처 트레이드오프와 실전 함정
문자열 필터링이나 프롬프트 구분자는 적응형 공격에 반복 우회된다. 구조적 방어는 [[read-write-session-separation|세션 분리]]와 도구 권한 제한을 요구하며, 이는 작업 유연성과의 트레이드오프를 낳는다.

## 관련 장
- [[ch03-limits-of-inbox-model]]
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 문서
- [[inbox-model]]
- [[biba]]
- [[dual-llm-pattern]]
- [[camel]]
- [[fides]]

## 출처
[@greshake2023], [@liu2024]
