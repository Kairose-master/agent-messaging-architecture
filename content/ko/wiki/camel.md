---
title: "CaMeL"
slug: "camel"
lang: "ko"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents"]
---

# CaMeL

> **정의:** 신뢰된 사용자 요청에서 제어 흐름 코드를 먼저 생성하고, 비신뢰 데이터는 능력(capability) 메타데이터를 단 데이터 흐름 그래프 위에서만 이동하게 해 프롬프트 인젝션을 설계 단계에서 차단하는 시스템이다([@debenedetti2025]).

## 이 책에서의 역할
5장에서 [[dual-llm-pattern|이중 LLM 패턴]]을 언어 런타임과 능력 기반 보안으로 정교화한 대표 연구로 비교·분석된다.

## 아키텍처 트레이드오프와 실전 함정
제어 흐름 탈취와 무단 데이터 유출에 매우 강한 결정론적 보장을 주지만, 외부 대화 내용에 따라 동적으로 탐색 계획을 크게 바꿔야 하는 자유형 메시징에서는 표현 제약이 생긴다.

## 관련 장
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 문서
- [[dual-llm-pattern]]
- [[fides]]
- [[indirect-prompt-injection]]

## 출처
[@debenedetti2025], [@debenedetti2024]
