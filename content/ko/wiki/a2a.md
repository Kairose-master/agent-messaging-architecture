---
title: "A2A 프로토콜"
slug: "a2a"
lang: "ko"
category: "Protocols & Standards"
chapters: ["ch07-transport-and-identity"]
---

# A2A 프로토콜

> **정의:** 서로 다른 에이전트 애플리케이션이 Agent Card 발견, 비동기 태스크 수명 주기, 스트리밍·푸시 알림으로 상호운용하도록 정의한 개방형 프로토콜(v1.0.0)이다([@a2a], [@ehtesham2025]).

## 이 책에서의 역할
7장과 9장에서 서비스 간 태스크 위임 표준으로 분석되며, 로컬 우선 E2EE 피어 메시징과의 계층 분담을 설명한다.

## 아키텍처 트레이드오프와 실전 함정
이질적 에이전트 서비스 간 태스크 계약에 강하지만, 종단 간 암호화·소유자 기밀 해제 증명·로컬 세션 격리는 프로토콜이 자동 보장하지 않으므로 구현자가 보완해야 한다.

## 관련 장
- [[ch07-transport-and-identity]]

## 관련 위키 문서
- [[mcp]]
- [[anp]]
- [[fipa-acl-kqml]]

## 출처
[@a2a], [@ehtesham2025]
