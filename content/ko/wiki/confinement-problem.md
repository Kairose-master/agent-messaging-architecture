---
title: "봉쇄 문제"
slug: "confinement-problem"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# 봉쇄 문제

> **정의:** 신뢰할 수 없는 프로그램에 민감 데이터를 맡겼을 때 합법 채널·저장 채널뿐 아니라 타이밍 같은 은닉 채널(covert channel)을 통한 유출까지 막을 수 있는지를 묻는 고전 문제다([@lampson1973]).

## 이 책에서의 역할
4장과 9장에서 에이전틱 메시징에서도 응답 지연·발화 여부 같은 저대역 은닉 채널을 완전히 없앨 수 없으므로, 사전 강제와 사후 감사를 결합해야 한다는 현실적 한계를 짚는다.

## 아키텍처 트레이드오프와 실전 함정
은닉 채널을 완전히 닫으려면 고정 지연·더미 트래픽 등 막대한 성능 비용이 든다. 실무에서는 대역폭이 큰 저장·합법 채널을 우선 차단하고 이상 행위를 로그와 예산으로 탐지한다.

## 관련 장
- [[ch04-classical-ifc]]

## 관련 위키 문서
- [[information-flow-control]]
- [[causal-log]]
- [[bot-loop-prevention]]

## 출처
[@lampson1973]
