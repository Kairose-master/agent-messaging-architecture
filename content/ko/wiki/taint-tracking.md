---
title: "오염 추적"
slug: "taint-tracking"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc","ch05-ifc-for-llm-agents","ch08-case-study-peersync"]
---

# 오염 추적

> **정의:** 외부의 신뢰할 수 없는 입력에 오염(taint) 표시를 붙여 런타임 전파 경로를 추적하고 고권한 싱크(sink) 유입을 차단하는 동적 정보 흐름 기법이다([@sabelfeld2003]).

## 이 책에서의 역할
4·5·8장에서 원격 피어 메시지를 신뢰된 로컬 명령과 구분하는 1차 방어선으로 다뤄진다. BotArk PeerSync([@botark_i195], [@botark_rfc])는 단순 JSON 플래그가 아닌 메인 프로세스 브랜드 타입으로 단방향 taint를 강제한다.

## 아키텍처 트레이드오프와 실전 함정
기존 런타임에 적용하기 쉽지만 암묵적 제어 흐름과 LLM 내부 토큰 혼합은 완전히 추적하지 못한다. 따라서 [[read-write-session-separation|세션 분리]]와 결합해야 실효성이 생긴다.

## 관련 장
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[information-flow-control]]
- [[indirect-prompt-injection]]
- [[peer-room-isolation]]

## 출처
[@sabelfeld2003], [@botark_i195], [@botark_rfc]
