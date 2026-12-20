---
title: "분산 레이블 모델"
slug: "decentralized-label-model"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# 분산 레이블 모델

> **정의:** 각 데이터 값에 '소유자: 허가된 독자 집합' 쌍의 목록을 부착하고, 값들이 결합될 때 모든 소유자의 제약을 교집합으로 보존하는 [[difc|DIFC]] 형식 모델이다([@myers1997], [@myers2000]).

## 이 책에서의 역할
4장과 6장에서 '오직 데이터 소유자만 자신의 기밀 정책을 완화할 수 있다'는 소유자 승인 게이트의 이론적 근거를 제공한다.

## 아키텍처 트레이드오프와 실전 함정
복수 소유자의 데이터를 합쳐 요약하면 독자 집합이 급격히 좁아진다. 실무에서는 방별 데이터와 개인 로컬 데이터를 섞지 않고 [[peer-room-isolation|격리 세션]]으로 경계를 나눈다.

## 관련 장
- [[ch04-classical-ifc]]

## 관련 위키 문서
- [[difc]]
- [[declassification]]
- [[owner-approval-gate]]

## 출처
[@myers1997], [@myers2000]
