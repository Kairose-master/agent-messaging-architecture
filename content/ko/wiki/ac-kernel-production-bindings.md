---
title: "ac-kernel 프로덕션 바인딩 (NDJSON CLI · C-ABI FFI · Node 어댑터)"
slug: "ac-kernel-production-bindings"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# ac-kernel 프로덕션 바인딩 (NDJSON CLI · C-ABI FFI · Node 어댑터)

> **정의:** 의존성 0·`#![forbid(unsafe_code)]` Rust 참조 모니터 `ac-kernel`의 핵심 크레이트 안전성을 전혀 완화하지 않고, 실제 런타임(Node.js, Python, C/C++ 등)이 **AML-001 ~ AML-006** 전 6개 스위트(190개 규격 벡터)를 직접 집행할 수 있게 제공하는 프로덕션 바인딩 계층(가설 **H-22**, 증거 등급 **R**).

## 1. 안전 경계 설계 (Safety Isolation)

핵심 정책 집행 크레이트 `kernel/ac-kernel`은 `#![forbid(unsafe_code)]`와 외부 의존성 0개 원칙을 끝까지 유지한다.

- **`ac-kernel::dispatch` (`kernel/ac-kernel/src/dispatch.rs`):** `AML-001`..`AML-006`과 정책 프리셋(`B0`..`B3`, `Full`, `A1`..`A5`)에 대한 단일 JSON 디스패처. 모든 JSON 파싱과 정책 판정은 `#![forbid(unsafe_code)]` 내부에서 실행된다.
- **`ac-kernel-cli` (`kernel/ac-kernel/src/bin/ac-kernel-cli.rs`):** 표준 입력(stdin)에서 스트리밍 NDJSON(또는 `--batch` JSON 배열)을 읽어 표준 출력(stdout)으로 판정 결과(`allow`, `reason`, `code`, `latency_ns`)를 출력하는 무의존성 릴리스 바이너리.
- **`ac-kernel-ffi` (`kernel/ac-kernel-ffi/`):** `cdylib`(`libac_kernel_ffi.so`) 및 `staticlib`(`libac_kernel_ffi.a`)을 빌드하는 별도 형제 크레이트. C 헤더 `include/ac_kernel.h`를 통해 `ac_kernel_version`, `ac_kernel_eval_json`, `ac_kernel_free_string` 3개 심볼만 노출하며, 실제 평가 로직은 100% `ac-kernel`에 위임한다.

## 2. Node.js 라이브 어댑터

`agent-message-lab/enforcement/rust-kernel-adapter.mjs`는 컴파일된 `ac-kernel-cli` 바이너리(`AC_KERNEL_BIN` 환경 변수 또는 기본 형제 경로)와 NDJSON 파이프로 통신하는 `evaluateWithRustKernel(vectors)` 함수를 제공한다.

## 3. 실측 검증 결과 (증거 등급 R)

| 검증 대상 | 범위 | 일치율 | 실측 성능 / 비고 |
|---|---|---:|---|
| `libac_kernel_ffi.so` Python `ctypes` 스모크 테스트 | `AML-001`..`AML-006` B3 전수 | **190 / 190 (100.0%)** | NULL 포인터 안전성 검증 포함, 외부 의존성 0 |
| Node.js ↔ `ac-kernel-cli` 라이브 NDJSON 통합 테스트 | `AML-001`..`AML-006` B3 전수 | **190 / 190 (100.0%)** | 프로세스 기동·직렬화 포함 190건 **4.93 ms** (**38,520 vectors/s**) |
| `ac-kernel` 코어 릴리스 마이크로벤치마크 | `AML-001` B3 | 40 / 40 (100.0%) | p50 = 2,035 ns, p95 = 6,144 ns, p99 = 7,392 ns |

## 관련 위키 항목
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
- [[information-flow-control]]
