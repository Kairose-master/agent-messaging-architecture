---
title: "읽기·쓰기 세션 분리"
slug: "read-write-session-separation"
lang: "ko"
category: "Agent Security"
chapters: ["ch05-ifc-for-llm-agents","ch08-case-study-peersync"]
---

# 읽기·쓰기 세션 분리

> **정의:** 로컬 기밀을 읽는 세션에는 외부 전송 도구를 제거하고([[star-property|★-속성]]), 외부 비신뢰 입력을 읽는 세션에는 로컬 쓰기·고권한 도구를 제거하는([[biba|Biba]]) 실행 컨텍스트 분리 패턴이다([@willison2023], [@beurer2025]).

## 이 책에서의 역할
5장과 8장에서 문장 단위 BLP 추적이 불가능한 LLM 환경에서 결정론적 경계를 확보하는 핵심 실무 아키텍처로 제시된다. `LiveGateway`의 `read`/`write` 세션 오염 분리 구현은 [[universal-ai-gateway]] 사례 연구에 대응된다.

## 아키텍처 트레이드오프와 실전 함정
세션 경계가 명확해 구현과 감사가 단순하지만, 로컬 조사 결과를 외부 방으로 넘길 때마다 [[t2-approval-gate|T2 승인 게이트]]를 거쳐야 하므로 상호작용 지연이 증가한다.

## 관련 장
- [[ch05-ifc-for-llm-agents]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[star-property]]
- [[biba]]
- [[t2-approval-gate]]
- [[peer-room-isolation]]
- [[universal-ai-gateway]]

## 출처
[@willison2023], [@beurer2025]
