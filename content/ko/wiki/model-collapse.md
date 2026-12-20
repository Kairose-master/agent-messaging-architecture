---
title: "모델 붕괴"
slug: "model-collapse"
lang: "ko"
category: "Collaboration & Distortion"
chapters: ["ch02-bottlenecks-and-slop"]
---

# 모델 붕괴

> **정의:** 생성 모델이 이전 세대 모델이 생성한 합성 데이터로 재귀적으로 학습될 때 분포의 꼬리 정보가 소실되고 출력 품질이 퇴화하는 현상이다([@shumailov2024], [@shumailov2023]).

## 이 책에서의 역할
2장에서 조직 내 요약본 재요약(요약본 회귀)을 설명하는 구조적 유비로 인용된다. 단, Gerstgrasser 등([@gerstgrasser2024])이 보였듯 실제 데이터를 대체(replace)할 때 발생하며 누적(accumulate)하면 필연적이지 않다는 반론을 함께 다룬다.

## 아키텍처 트레이드오프와 실전 함정
학습 시점 현상을 추론 시점 협업에 물리적으로 동일시하는 오류를 피해야 한다. 실무 교훈은 '요약본이 원본 근거를 대체하지 못하게 출처 링크를 누적 유지하라'는 점이다.

## 관련 장
- [[ch02-bottlenecks-and-slop]]

## 관련 위키 문서
- [[ai-slop]]
- [[provenance]]

## 출처
[@shumailov2024], [@shumailov2023], [@gerstgrasser2024]
