---
title: "ac-kernel Production Bindings (NDJSON CLI, C-ABI FFI, Node Adapter)"
slug: "ac-kernel-production-bindings"
lang: "en"
category: "Information Flow Control"
chapters: ["ch05-ifc-for-llm-agents"]
---

# ac-kernel Production Bindings (NDJSON CLI, C-ABI FFI, Node Adapter)

> **Definition:** The production binding layer (hypothesis **H-22**, evidence grade **R**) that exposes the zero-dependency, `#![forbid(unsafe_code)]` Rust reference monitor `ac-kernel` to live runtimes (Node.js, Python, C/C++) across all six canonical suites **AML-001 through AML-006** (190 conformance vectors) without relaxing safety invariants in the core crate.

## 1. Safety Boundary Isolation

The core enforcement crate `kernel/ac-kernel` strictly retains `#![forbid(unsafe_code)]` and zero external dependencies.

- **`ac-kernel::dispatch` (`kernel/ac-kernel/src/dispatch.rs`):** Unified zero-dependency JSON dispatcher supporting `AML-001`..`AML-006` and policy presets (`B0`..`B3`, `Full`, `A1`..`A5`). All JSON parsing and reference-monitor evaluation remain inside `#![forbid(unsafe_code)]`.
- **`ac-kernel-cli` (`kernel/ac-kernel/src/bin/ac-kernel-cli.rs`):** Zero-dependency release binary reading streaming NDJSON (or `--batch` JSON arrays) from stdin and emitting exact JSON decisions (`allow`, `reason`, `code`, `latency_ns`) to stdout.
- **`ac-kernel-ffi` (`kernel/ac-kernel-ffi/`):** Separate sibling crate building `cdylib` (`libac_kernel_ffi.so`) and `staticlib` (`libac_kernel_ffi.a`) with zero external dependencies. Exposes `ac_kernel_version`, `ac_kernel_eval_json`, and `ac_kernel_free_string` via `include/ac_kernel.h`, delegating 100% of logic to `ac-kernel`.

## 2. Live Node.js Adapter

`agent-message-lab/enforcement/rust-kernel-adapter.mjs` provides `evaluateWithRustKernel(vectors)`, streaming NDJSON requests to the compiled `ac-kernel-cli` binary (via `AC_KERNEL_BIN` or default sibling release path) and returning exact kernel decisions plus measured wall-clock throughput.

## 3. Verified Results (Evidence Grade R)

| Target | Scope | Parity | Measured Result / Notes |
|---|---|---:|---|
| `libac_kernel_ffi.so` Python `ctypes` smoke test | `AML-001`..`AML-006` B3 | **190 / 190 (100.0%)** | Includes NULL-pointer safety check; 0 external deps |
| Live Node.js ↔ `ac-kernel-cli` NDJSON integration test | `AML-001`..`AML-006` B3 | **190 / 190 (100.0%)** | End-to-end 190 vectors in **4.93 ms** (**38,520 vectors/s**) incl. spawn & IPC |
| `ac-kernel` core release microbenchmark | `AML-001` B3 | 40 / 40 (100.0%) | p50 = 2,035 ns, p95 = 6,144 ns, p99 = 7,392 ns |

## Related Wiki Entries
- [[lean-theorem-traceability]]
- [[aml-001-ollama-empirical]]
- [[information-flow-control]]
