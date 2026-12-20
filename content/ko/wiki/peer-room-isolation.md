---
title: "피어 방 격리"
slug: "peer-room-isolation"
lang: "ko"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs","ch08-case-study-peersync"]
---

# 피어 방 격리

> **정의:** 외부 피어 방에서 실행되는 봇 세션을 로컬 메모리·이전 개인 채팅·로컬 파일·MCP 도구·내부 제어 마커가 전혀 없는 무맥락 환경으로 기본 격리하는 설계 원칙이다([@botark_i195], [@botark_rfc]).

## 이 책에서의 역할
6장과 8장에서 다중 소유자 협업 방의 안전한 기본값(default-deny baseline)으로 제시된다.

## 아키텍처 트레이드오프와 실전 함정
로컬 기밀 유출과 로컬 도구 탈취를 기본값에서 원천 차단하고 승인 피로도 줄인다. 단, 로컬 자료를 근거로 답해야 하는 작업에서는 명시적 opt-in 스코프나 [[owner-approval-gate|소유자 승인 게이트]] 연동이 필요하다.

## 관련 장
- [[ch06-declassification-and-causal-logs]]
- [[ch08-case-study-peersync]]

## 관련 위키 문서
- [[read-write-session-separation]]
- [[taint-tracking]]
- [[owner-approval-gate]]
- [[botark-peersync]]

## 출처
[@botark_i195], [@botark_rfc]
