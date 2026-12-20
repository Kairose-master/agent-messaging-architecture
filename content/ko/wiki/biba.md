---
title: "비바 무결성 모델"
slug: "biba"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc","ch05-ifc-for-llm-agents"]
---

# 비바 무결성 모델

> **정의:** [[bell-lapadula|BLP]]의 수학적 쌍대로, 고신뢰 주체가 저신뢰 데이터를 읽지 않고(No Read Down) 저신뢰 주체가 고신뢰 상태에 쓰지 못하게(No Write Up) 강제하는 무결성 모델이다([@biba1977]).

## 이 책에서의 역할
4·5장에서 외부 피어 메시지가 로컬 장기 메모리나 고권한 MCP 도구를 오염시키지 못하게 막는 [[indirect-prompt-injection|간접 프롬프트 인젝션]] 방어의 이론적 토대다.

## 아키텍처 트레이드오프와 실전 함정
엄격한 No Read Down을 그대로 적용하면 에이전트가 외부 메시지를 아예 읽지 못한다. 따라서 [[dual-llm-pattern|이중 LLM]]이나 [[peer-room-isolation|무맥락 피어 방 격리]]처럼 '외부 입력을 읽는 세션을 저신뢰로 격리해 No Write Up만 강제'하는 형태가 실용적이다.

## 관련 장
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 문서
- [[bell-lapadula]]
- [[indirect-prompt-injection]]
- [[dual-llm-pattern]]
- [[peer-room-isolation]]

## 출처
[@biba1977]
