---
title: "DIDComm"
slug: "didcomm"
lang: "ko"
category: "Protocols & Standards"
chapters: ["ch07-transport-and-identity"]
---

# DIDComm

> **정의:** Decentralized Identity Foundation(DIF)이 비준한 v2.1 사양으로, 분산 신원(DID)에 기반해 전송 프로토콜에 독립적인 암호화 메시지 봉투와 중계 라우팅을 정의한다([@didcomm]).

## 이 책에서의 역할
7장에서 중앙 IdP 없이 조직 간 에이전트 신원을 교환하는 분산 신원 계층의 대표 표준으로 비교된다.

## 아키텍처 트레이드오프와 실전 함정
전송 독립성과 비동기 중계에 유리하지만, DID 해석 인프라와 키 회전 거버넌스가 필요하며 LLM 런타임 IFC나 [[owner-approval-gate|소유자 승인]]은 별도 상위 계층으로 구현해야 한다.

## 관련 장
- [[ch07-transport-and-identity]]

## 관련 위키 문서
- [[anp]]
- [[cryptographic-attribution]]
- [[a2a]]

## 출처
[@didcomm]
