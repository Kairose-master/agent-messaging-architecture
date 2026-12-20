---
title: "벨-라파둘라 모델"
slug: "bell-lapadula"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc","ch05-ifc-for-llm-agents"]
---

# 벨-라파둘라 모델

> **정의:** 다중 보안 등급 시스템에서 기밀성을 보장하기 위해 단순 보안 속성(No Read Up)과 [[star-property|★-속성(No Write Down)]]을 정의한 형식 보안 모델이다([@bell1976]).

## 이 책에서의 역할
4장에서 기밀성 IFC의 원전으로 소개되며, 5장에서는 세션 단위 적용의 유효성과 자유 형식 LLM 문장 단위 적용의 한계([@botark_i195])를 함께 분석한다.

## 아키텍처 트레이드오프와 실전 함정
세션 단위 No Write Down은 런타임에서 결정론적으로 강제할 수 있다. 그러나 LLM 출력 문장마다 기밀 라벨을 자동 부착하려는 시도는 모델의 자가 분류 비신뢰성 때문에 실패한다.

## 관련 장
- [[ch04-classical-ifc]]
- [[ch05-ifc-for-llm-agents]]

## 관련 위키 문서
- [[star-property]]
- [[biba]]
- [[lattice-model]]
- [[read-write-session-separation]]

## 출처
[@bell1976], [@botark_i195]
