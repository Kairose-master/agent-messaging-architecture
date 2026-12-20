---
title: "Noise XX 핸드셰이크"
slug: "noise-xx"
lang: "ko"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity","ch08-case-study-peersync"]
---

# Noise XX 핸드셰이크

> **정의:** 두 피어가 사전에 상대방의 정적 공개키를 모르는 상태에서 3개 메시지(`-> e`, `<- e, ee, s, es`, `-> s, se`)로 상호 인증과 전송 암호 키 합의를 완료하는 Noise 프레임워크 패턴이다([@perrin2018]).

## 이 책에서의 역할
7·8장에서 CA 없는 로컬 우선 피어 전송 암호의 핵심으로 다뤄지며, BotArk PeerSync에서 병합된 공유 암호 모듈([@botark_pr212], [@botark_pr214])의 실제 기반이다.

## 아키텍처 트레이드오프와 실전 함정
사전 키 배포 없이 상호 인증과 전방향 비밀성을 제공하지만, 최초 연결 시 MITM을 막으려면 대역 외 키 지문/SAS 확인과 이후 불변 정적 키 고정(pinning)이 필수다. 키를 QR로 먼저 아는 경우에는 `Noise_IKpsk2`([@botark_rfc])가 1-RTT로 유리하다.

## 관련 장
- [[ch07-transport-and-identity]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[cryptographic-attribution]]
- [[double-ratchet]]
- [[botark-peersync]]

## 출처
[@perrin2018], [@botark_pr212], [@botark_pr214], [@botark_rfc]
