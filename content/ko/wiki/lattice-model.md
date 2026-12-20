---
title: "격자 모델"
slug: "lattice-model"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# 격자 모델

> **정의:** 보안 클래스 집합 $\mathcal{L}$, 흐름 순서 $\sqsubseteq$, 최소 상계($\sqcup$), 최대 하계($\sqcap$)로 구성된 대수 구조로 정보 흐름을 정식화한 모델이다([@denning1976]).

## 이 책에서의 역할
4장에서 단순 선형 등급(High/Low)을 넘어 서로 비교 불가능한 고객사·프로젝트 구획($C_A, C_B$)의 결합($C_A \sqcup C_B$)을 표현하는 수학적 어휘를 제공한다.

## 아키텍처 트레이드오프와 실전 함정
구획 수가 늘어날수록 정책 조합과 라벨 크리프 관리가 복잡해진다. 실무에서는 세션 단위의 소수 구획으로 단순화하고 예외는 소유자 승인으로 처리한다.

## 관련 장
- [[ch04-classical-ifc]]

## 관련 위키 문서
- [[information-flow-control]]
- [[bell-lapadula]]
- [[difc]]

## 출처
[@denning1976]
