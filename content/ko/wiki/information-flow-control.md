---
title: "정보 흐름 제어"
slug: "information-flow-control"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# 정보 흐름 제어

> **정의:** 단일 시점의 접근 허용 여부가 아니라, 읽힌 데이터가 시스템 내부와 외부 채널로 전파되는 종단 간 방향을 보안 레이블과 정책으로 강제하는 보안 패러다임이다([@denning1976], [@sabelfeld2003]).

## 이 책에서의 역할
4~6장의 이론적 척추로, 접근 제어(ACL)만으로는 '기밀 읽기 + 외부 쓰기' 결합 유출을 막지 못함을 보이고 [[bell-lapadula|BLP]], [[biba|Biba]], [[difc|DIFC]], [[fides|FIDES]]를 하나의 틀로 묶는다.

## 아키텍처 트레이드오프와 실전 함정
강한 종단 간 보장을 제공하지만, 엄격한 비간섭만 강제하면 협업이 마비된다(라벨 크리프). 따라서 [[declassification|명시적 기밀 해제]]와 [[causal-log|감사 로그]]가 반드시 동반되어야 한다.

## 관련 장
- [[ch04-classical-ifc]]

## 관련 위키 문서
- [[bell-lapadula]]
- [[biba]]
- [[lattice-model]]
- [[difc]]
- [[declassification]]

## 출처
[@denning1976], [@sabelfeld2003]
