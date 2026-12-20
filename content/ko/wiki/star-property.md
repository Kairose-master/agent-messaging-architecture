---
title: "★-속성 (No Write Down)"
slug: "star-property"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# ★-속성 (No Write Down)

> **정의:** 높은 기밀 등급($H$)의 정보를 읽은 주체나 세션이 자신보다 낮은 기밀 등급($L$)의 객체나 채널로 쓰기를 수행하지 못하게 막는 [[bell-lapadula|BLP]]의 핵심 규칙이다([@bell1976]).

## 이 책에서의 역할
로컬 기밀을 읽은 에이전트 세션이 외부 피어 방에 직접 전송 도구를 호출하지 못하게 차단하는 [[read-write-session-separation|읽기·쓰기 세션 분리]]의 수학적 근거다.

## 아키텍처 트레이드오프와 실전 함정
높은 등급에서 낮은 등급으로의 정당한 협업 응답까지 일괄 차단하므로, 실무에서는 반드시 [[t2-approval-gate|T2 승인 게이트]] 같은 명시적 [[declassification|기밀 해제]] 경로를 별도로 설계해야 한다.

## 관련 장
- [[ch04-classical-ifc]]

## 관련 위키 문서
- [[bell-lapadula]]
- [[read-write-session-separation]]
- [[declassification]]
- [[t2-approval-gate]]

## 출처
[@bell1976]
