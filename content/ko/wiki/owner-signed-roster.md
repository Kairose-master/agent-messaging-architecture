---
title: "소유자 서명 로스터"
slug: "owner-signed-roster"
lang: "ko"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# 소유자 서명 로스터

> **정의:** 다중 소유자 그룹 방에서 관리자(소유자)의 Ed25519 키로 서명되고 `epoch`와 `prevHash`로 체인화되는 멤버·봇 명단 설계 프리미티브다([@botark_rfc]).

## 이 책에서의 역할
7장과 8장에서 BotArk PeerSync PR 3a **설계 단계** 구조로 소개되며, 중계·포워딩 환경에서 방 구성원 변조와 이중 제시(equivocation)를 탐지한다.

## 아키텍처 트레이드오프와 실전 함정
중앙 서버 없이 일관된 멤버십 검증이 가능하지만, 관리자 단일 키에 의존하므로 동일 에포크에 두 로스터가 관측될 때 충돌 표시·병합 거부 규칙을 반드시 구현해야 한다(조회 시점 미구현).

## 관련 장
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[bot-cert]]
- [[cryptographic-attribution]]
- [[mls]]
- [[botark-peersync]]

## 출처
[@botark_rfc]
