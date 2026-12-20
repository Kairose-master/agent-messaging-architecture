---
title: "소유자 승인 게이트"
slug: "owner-approval-gate"
lang: "ko"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# 소유자 승인 게이트

> **정의:** 교차 계정 피어 방으로 나가는 봇 응답—특히 로컬 맥락이 관여한 응답—에 대해 봇의 소유자가 발송 전 직접 승인하도록 강제하는 발신 통제 장치다([@botark_i195]).

## 이 책에서의 역할
6장과 8장에서 BotArk PeerSync PR 3b 설계 합의로 소개되며, LLM 자가 분류의 비신뢰성을 보완하는 현실적 기밀 해제 구현체다.

## 아키텍처 트레이드오프와 실전 함정
단발성 승인 원칙을 지키지 않고 영구 자동 허용으로 풀면 경계가 무력화된다. 반대로 [[peer-room-isolation|무맥락 격리 세션]]과 조합하면 로컬 맥락이 없는 단순 응답의 승인 부담을 줄일 수 있다.

## 동반 연구
동반 원고는 승인을 정확한 발송 바이트, 최종 수신자와 가시성, 유효 기간, 일회용 nonce에 결속하며, 만료만으로는 유효 기간 안의 재사용을 막을 수 없다고 지적한다([@ifcboundaries_v3]).

## 관련 장
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[t2-approval-gate]]
- [[declassification]]
- [[peer-room-isolation]]
- [[botark-peersync]]

## 출처
[@botark_i195], [@ifcboundaries_v3]
