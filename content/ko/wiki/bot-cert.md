---
title: "봇 인증서 (BotCert)"
slug: "bot-cert"
lang: "ko"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# 봇 인증서 (BotCert)

> **정의:** 봇에 독립 장기 키를 부여하지 않고, 소유자의 Ed25519 키가 특정 방·스코프(`room.reply`)·만료 기한($\le 30$일)에 서명해 봇 발화 권한을 위임하는 설계 프리미티브다([@botark_rfc]).

## 이 책에서의 역할
7장과 8장에서 BotArk PeerSync PR 3b **설계 단계** 위임 모델로 다뤄지며, 봇의 모든 응답 프레임 역시 소유자 서명과 연결된다.

## 아키텍처 트레이드오프와 실전 함정
키 관리 표면을 최소화하고 소유자 단위의 즉각적 철회(recall)가 가능하지만, 모든 발화가 소유자 키 경로를 거치므로 로컬 키 저장소의 fail-closed 보안이 전제되어야 한다(조회 시점 미구현).

## 관련 장
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[owner-signed-roster]]
- [[cryptographic-attribution]]
- [[botark-peersync]]

## 출처
[@botark_rfc]
