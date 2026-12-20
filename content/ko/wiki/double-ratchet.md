---
title: "더블 래칫"
slug: "double-ratchet"
lang: "ko"
category: "Transport & Identity"
chapters: ["ch07-transport-and-identity"]
---

# 더블 래칫

> **정의:** 대칭키 KDF 체인 래칫과 Diffie-Hellman 래칫을 결합해 1:1 비동기 종단 간 암호화 메시징에서 전방향 비밀성(FS)과 침해 후 보안(PCS)을 제공하는 알고리즘이다([@perrin2025]).

## 이 책에서의 역할
7장에서 인간용 E2EE 메신저가 검증한 키 갱신 계보를 정리하고, 장기 1:1 피어 세션의 키 수명 관리와 대비하기 위해 다뤄진다.

## 아키텍처 트레이드오프와 실전 함정
메시지별 키 갱신과 침해 후 복구력이 뛰어나지만, 비동기 상태 동기화와 그룹 확장성 측면에서는 다자 방에 직접 쓰기보다 [[mls|MLS]]나 쌍별 Noise 세션과 비교해 선택해야 한다.

## 관련 장
- [[ch07-transport-and-identity]]

## 관련 위키 문서
- [[noise-xx]]
- [[mls]]
- [[didcomm]]

## 출처
[@perrin2025]
