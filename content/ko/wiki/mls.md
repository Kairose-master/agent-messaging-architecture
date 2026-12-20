---
title: "MLS"
slug: "mls"
lang: "ko"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity"]
---

# MLS

> **정의:** 대규모 그룹 종단 간 암호화 메시징을 위해 IETF가 RFC 9420으로 표준화한 프로토콜로, TreeKEM 기반 $O(\log n)$ 그룹 키 합의와 에포크 상태 전이를 제공한다([@barnes2023]).

## 이 책에서의 역할
7장에서 소규모 쌍별 Noise 팬아웃(예: 16명 이하)이 수십~수백 명 규모의 조직 에이전트 방으로 확장될 때의 표준 진화 경로로 제시된다.

## 아키텍처 트레이드오프와 실전 함정
대규모 그룹의 키 회전 효율이 뛰어나지만, 소규모 P2P 방에서는 TreeKEM 상태 기계와 전달 서비스(DS) 연동 복잡도가 과도할 수 있다.

## 관련 장
- [[ch07-transport-and-identity]]

## 관련 위키 문서
- [[double-ratchet]]
- [[noise-xx]]
- [[owner-signed-roster]]

## 출처
[@barnes2023]
