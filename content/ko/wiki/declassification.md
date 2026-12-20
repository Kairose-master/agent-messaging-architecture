---
title: "기밀 해제"
slug: "declassification"
lang: "ko"
category: "Declassification & Audit"
chapters: ["ch06-declassification-and-causal-logs"]
---

# 기밀 해제

> **정의:** 높은 기밀 등급의 정보에서 파생된 결과물을 명시적 정책과 권한 아래 낮은 기밀 등급 채널로 방출하도록 허가하는 통제된 보안 완화 절차다([@sabelfeld2009]).

## 이 책에서의 역할
6장에서 Sabelfeld와 Sands의 네 차원(What, Who, Where, When)을 통해 [[t2-approval-gate|T2 승인 게이트]]와 [[owner-approval-gate|소유자 승인 게이트]]를 형식적으로 정당화하는 이론적 기둥이다.

## 아키텍처 트레이드오프와 실전 함정
기밀 해제가 없으면 협업이 불가능하고, 반대로 기밀 해제 조건(특히 Who 차원)이 느슨하면 IFC 전체가 우회된다. 봇 스스로 기밀 해제를 승인해서는 안 된다.

## 동반 연구
동반 제3판 원고는 요약을 기밀 해제가 아닌 변환으로 다룬다. 생성 출력의 레이블은 보이는 모든 의존성 레이블을 합류한 값이며, 레이블을 낮추는 일은 여전히 권한 있는 행위로 남는다([@ifcboundaries_v3]).

## 관련 장
- [[ch06-declassification-and-causal-logs]]

## 관련 위키 문서
- [[t2-approval-gate]]
- [[owner-approval-gate]]
- [[star-property]]
- [[decentralized-label-model]]

## 출처
[@sabelfeld2009], [@myers2000], [@ifcboundaries_v3]
