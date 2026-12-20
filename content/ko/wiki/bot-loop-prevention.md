---
title: "봇 루프(핑퐁) 방지"
slug: "bot-loop-prevention"
lang: "ko"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# 봇 루프(핑퐁) 방지

> **정의:** 자율 봇들이 서로의 응답을 연쇄적으로 재호출해 비용 폭주와 채널 마비를 일으키는 현상을 원격 비기동 기본값·홉 수·시간당 응답 수·바이트 예산으로 결정론적으로 차단하는 설계 기법이다([@botark_rfc]).

## 이 책에서의 역할
7장과 8장에서 BotArk PeerSync PR 3b **설계 단계** 가드레일로 다뤄진다(조회 시점 구현 코드 없음).

## 아키텍처 트레이드오프와 실전 함정
예산을 너무 낮게 잡으면 정당한 다단계 교차 검증이 중간에 끊기고, 너무 높게 잡으면 핑퐁 폭주 비용을 막지 못한다. 소유자 호출 기본값과 [[owner-approval-gate|승인 게이트]]가 가장 확실한 차단기다.

## 관련 장
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[owner-approval-gate]]
- [[bot-cert]]
- [[botark-peersync]]

## 출처
[@botark_rfc]
