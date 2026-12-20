---
title: "인박스 모델"
slug: "inbox-model"
lang: "ko"
category: "Messaging Models"
chapters: ["ch03-limits-of-inbox-model"]
---

# 인박스 모델

> **정의:** 이메일처럼 비동기 자유 텍스트 메시지를 단일 수신함으로 모아 처리하는 통신 패러다임이다([@whittaker1996], [@dabbish2006]).

## 이 책에서의 역할
3장에서 에이전트 통신의 직관적 대안으로 검토되지만, 권한 경계 부재·[[indirect-prompt-injection|간접 프롬프트 인젝션]]·요약본 회귀 때문에 주 통신 계층으로 부적합함을 논증하는 대상이다.

## 아키텍처 트레이드오프와 실전 함정
도메인 간 연합과 인간 호환성이 뛰어나 보조 알림 채널로는 유용하지만, 데이터와 제어 평면이 섞여 있어 고권한 에이전트에 직접 연결하면 치명적 보안 구멍이 된다.

## 관련 장
- [[ch03-limits-of-inbox-model]]

## 관련 위키 문서
- [[indirect-prompt-injection]]
- [[ai-slop]]
- [[fipa-acl-kqml]]

## 출처
[@whittaker1996], [@dabbish2006], [@kooti2015]
