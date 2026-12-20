---
title: "이중 LLM 패턴"
slug: "dual-llm-pattern"
lang: "ko"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents"]
---

# 이중 LLM 패턴

> **정의:** 도구 호출 권한을 가진 권한 있는 LLM(Privileged LLM)과 비신뢰 외부 데이터를 읽지만 도구 권한이 없는 격리된 LLM(Quarantined LLM)을 분리하는 설계 패턴이다([@willison2023]).

## 이 책에서의 역할
5장에서 [[biba|Biba]]의 무결성 원칙을 LLM 에이전트에 처음 실용적으로 번역한 기준 패턴이며, 이후 [[camel|CaMeL]]과 [[read-write-session-separation|읽기·쓰기 세션 분리]]의 출발점이 된다.

## 아키텍처 트레이드오프와 실전 함정
구현이 직관적이지만, 격리된 LLM이 돌려준 텍스트를 권한 있는 LLM이 다시 읽고 분기 판단에 쓰면 간접 인젝션 경로가 되살아난다. 값 전달은 불투명 변수 핸들로 제한해야 한다.

## 관련 장
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 문서
- [[indirect-prompt-injection]]
- [[camel]]
- [[read-write-session-separation]]
- [[biba]]

## 출처
[@willison2023]
