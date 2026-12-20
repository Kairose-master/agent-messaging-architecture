---
title: "모델 컨텍스트 프로토콜"
slug: "mcp"
lang: "ko"
category: "Protocols & Standards"
chapters: ["ch07-transport-and-identity"]
---

# 모델 컨텍스트 프로토콜

> **정의:** LLM 에이전트가 외부 도구, 리소스, 프롬프트 컨텍스트에 표준화된 방식으로 연결되도록 정의한 프로토콜 사양(2026-07-28 버전)이다([@mcp]).

## 이 책에서의 역할
7장과 9장에서 '에이전트의 손발(도구 연결)' 계층으로 위치 지어지며, 다중 소유자 메시징 계층과 직교함을 명확히 한다.

## 아키텍처 트레이드오프와 실전 함정
로컬·원격 도구 통합을 획기적으로 단순화했지만, 다중 주체 정보 흐름 레이블을 강제하지 않으므로 피어 방 격리 세션에서는 로컬 MCP 서버 접근을 기본 차단해야 한다([@botark_i195]).

## 관련 장
- [[ch07-transport-and-identity]]

## 관련 위키 문서
- [[a2a]]
- [[anp]]
- [[peer-room-isolation]]

## 출처
[@mcp], [@ehtesham2025], [@botark_i195]
