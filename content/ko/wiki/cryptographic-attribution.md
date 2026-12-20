---
title: "암호학적 신원 귀속"
slug: "cryptographic-attribution"
lang: "ko"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity"]
---

# 암호학적 신원 귀속

> **정의:** UI 표시 이름이나 서버 주장이 아니라 고정 정적 공개키, 결정론적 `peerId`, 도메인 분리 키 결합, 작성자 서명 체인으로 메시지와 봇 발화의 소유 책임을 검증하는 속성이다([@perrin2018], [@botark_pr217]).

## 이 책에서의 역할
1장의 핵심 질문('누가, 누구의 권한으로 말했는가')에 대한 7장의 암호학적 해답이다.

## 아키텍처 트레이드오프와 실전 함정
전송 계층 인증(Noise)은 직전 홉만 증명하므로 다자 방 포워딩에서는 애플리케이션 프레임 수준의 원 작성자 서명이 별도로 필요하다. 키 분실 시 복구보다 fail-closed 폐기·재페어링이 안전하다.

## 관련 장
- [[ch07-transport-and-identity]]

## 관련 위키 문서
- [[noise-xx]]
- [[owner-signed-roster]]
- [[bot-cert]]
- [[botark-peersync]]

## 출처
[@perrin2018], [@botark_pr217], [@botark_rfc]
