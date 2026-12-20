---
title: "BotArk PeerSync"
slug: "botark-peersync"
lang: "ko"
category: "Case Study"
chapters: ["ch08-case-study-peersync"]
---

# BotArk PeerSync

> **정의:** 공개 저장소 `qybaihe/botark`에서 추진 중인 계정 간 로컬 우선 E2EE 피어 메시징 및 다중 소유자 에이전트 협업 방 아키텍처다([@botark_i175], [@botark_pr180], [@botark_i195]).

## 이 책에서의 역할
8장의 핵심 실전 사례로, 병합된 Noise XX 모듈([@botark_pr212], [@botark_pr214]), 리뷰 중인 신원·초대·피어 저장소([@botark_pr217]), 그리고 RFC 설계 항목([@botark_rfc])을 사실 그대로 구분해 검증한다.

## 아키텍처 트레이드오프와 실전 함정
모듈을 작게 쪼개 병합해 회귀를 막고 기본 거부·격리 세션·발신 승인 합의를 이끌어 냈지만, RFC의 `IKpsk2` 계획과 초기 `XX` 공유 모듈 간 정합 및 PR 2b/3a/3b 구현이 향후 과제로 남아 있다.

## 관련 장
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[noise-xx]]
- [[peer-room-isolation]]
- [[owner-approval-gate]]
- [[owner-signed-roster]]
- [[bot-cert]]
- [[bot-loop-prevention]]

## 출처
[@botark_i175], [@botark_pr180], [@botark_rfc], [@botark_i195], [@botark_pr212], [@botark_pr214], [@botark_pr217]
