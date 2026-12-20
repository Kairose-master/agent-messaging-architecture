---
title: "Asbestos·HiStar·Flume"
slug: "asbestos-histar-flume"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Asbestos·HiStar·Flume

> **정의:** [[difc|DIFC]]를 프로그래밍 언어가 아니라 운영체제 커널(Asbestos, HiStar)과 POSIX 사용자 공간 참조 모니터(Flume) 수준에서 구현한 세 대표 시스템이다([@efstathopoulos2005], [@zeldovich2006], [@krohn2007]).

## 이 책에서의 역할
4장에서 '신뢰할 수 없는 복잡한 계산 주체(LLM) 바깥의 작고 결정론적인 호스트 런타임이 경계를 강제해야 한다'는 에이전트 격리 아키텍처의 OS 선례로 인용된다.

## 아키텍처 트레이드오프와 실전 함정
커널 수준 강제(HiStar)는 신뢰 기반(TCB)이 작아 강력하지만 기존 생태계 이식 비용이 크다. Flume식 사용자 공간 게이트웨이 모델은 이식성이 높지만 프로세스 우회 경로 점검이 필수다.

## 관련 장
- [[ch04-classical-ifc]]

## 관련 위키 문서
- [[difc]]
- [[information-flow-control]]
- [[peer-room-isolation]]

## 출처
[@efstathopoulos2005], [@zeldovich2006], [@krohn2007]
