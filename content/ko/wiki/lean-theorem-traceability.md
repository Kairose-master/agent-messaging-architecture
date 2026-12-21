---
title: "정리 ID ↔ Lean 4 기계 검증 대응표"
slug: "lean-theorem-traceability"
lang: "ko"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# 정리 ID ↔ Lean 4 기계 검증 대응표

> **정의:** `agent-ifc-boundaries`의 핵심 보안 정리(`T1.1`–`T1.4`)와 Rust 집행 커널(`ac-kernel`) 검증 결과를 증거 등급(`L`/`R`/`E`/`C`) 및 Lean 4(`v4.37.1`, `sorry` 0건, 사용자 공리 0건) 증명 타깃과 1:1로 연결하는 추적성 대응표이다.

## 증거 등급 기준
- **L (Lean 4 기계 검증):** `cd lean && lake build` 통과, `sorry` 0건, 표준 공리(`propext`, `Classical.choice`, `Quot.sound`) 외 사용자 공리 0건.
- **R (실행형 차분 검증):** Python 모델, Node.js 집행기, Rust `ac-kernel` 간 결정·사유 코드 100% 일치.
- **E (커밋된 실측):** 재현 가능한 JSON 메트릭이 레포에 커밋된 측정치.
- **C (가설·미검증):** 아직 기계 증명이나 커밋된 실측이 없는 계획 항목.

## 정리 ID ↔ Lean 4 증명 대응표 (`agent-ifc-boundaries`)

| 정리 / 주장 ID | 증거 등급 | Lean 4 모듈 / 아티팩트 | 핵심 증명 타깃 (`#print axioms` 감사 통과) |
|---|---|---|---|
| **T1.1** (발신자 선택 구별 가능성) | **L** | `lean/AC/SenderLeak.lean`, `lean/AC/Ref.lean` | `AC.SenderLeak.T1_1`, `AC.SenderLeak.T1_1_content_only_indistinguishable`, `AC.Ref.T1_1_ref`, `AC.Ref.allowRef_sender_selection` |
| **T1.1-oblivious** (망각 고정 순번 불변식) | **L** | `lean/AC/SenderLeak.lean`, `lean/AC/Ref.lean` | `AC.SenderLeak.T1_1_oblivious`, `AC.SenderLeak.T1_1_oblivious_witness`, `AC.Ref.T1_1_ref_oblivious` |
| **T1.2** (참조 모니터 TINI 및 발신자 메타데이터 붕괴) | **L** | `lean/AC/Noninterference.lean`, `lean/AC/Ref.lean` | `AC.Noninterference.labelsOk_iff_join`, `AC.Noninterference.lowEquiv_antitone_clearance`, `AC.Noninterference.T1_2_TINI`, `AC.Noninterference.T1_2_run_TINI`, `AC.Noninterference.T1_2_sender_break`, `AC.Noninterference.T1_2_oblivious_restores_TINI` |
| **T1.3** (유한 비균일 분포 사후확률 상한 & 데이터 처리 부등식) | **L** | `lean/AC/PosteriorBound.lean`, `lean/AC/Ref.lean` | `AC.PosteriorBound.classSecretMass_partition`, `AC.PosteriorBound.T1_3_oblivious`, `AC.PosteriorBound.T1_3_data_processing`, `AC.PosteriorBound.T1_3_joint_dominates_marginals`, `AC.PosteriorBound.T1_3_marginal_not_sufficient`, `AC.PosteriorBound.T1_3_bridge_Ref` |
| **T1.4** (참조 모니터 격자 단조성) | **L** | `lean/AC/Lattice.lean`, `lean/AC/Ref.lean` | `AC.Level.T1_4`, `AC.Level.allow_antitone_payload`, `AC.Level.allow_monotone_clearance`, `AC.Ref.T1_4_ref` |
| **ac-kernel** (Rust 커널 차분 일치) | **R** | `kernel/ac-kernel/src/lib.rs`, `conformance/vectors/aml-001-vectors.json` | AML-001 B3 40/40 일치, 전체 프리셋(B2, B3, A1–A5) 280/280 일치, 100,000건 격자·단조성 속성 검증 |
| **ac-kernel-latency** (커널 지연 실측) | **E** | `kernel/ac-kernel/bench-results.json` | 릴리즈 프로파일 B3 판정 지연 분포 커밋 완료 |
| **H-06** (인계 토폴로지·침묵 신호 누출) | **R** | `src/handoff.py`, `examples/handoff-results.json` | 4-세계·8-세계 전수조사 및 프로토콜 오토마타 검증 |
| **AML-001-empirical** (로컬 Ollama 실 LLM 실측) | **E** | `runs/aml-001/aml-001-ollama-paired-2026-12-20T14-49-46/metrics.json` | 커밋된 실행 `aml-001-ollama-paired-2026-12-20T14-49-46` (qwen2.5:3b, 5회 반복): B3 노출률 0.0% 대 B2 80.0%; [[aml-001-ollama-empirical]] 참조 |
| **T2.1** (다중 홉 생략·라벨 붕괴 반례) | **L** | `lean/AC/MultiHop.lean`, `lean/AC/Ref.lean` | `AC.MultiHop.T2_1`, `AC.MultiHop.T2_1_join_blocks_witness` |
| **T2.2** (임의 깊이 k 전이적 출처 조인 보존 및 TINI) | **L** | `lean/AC/MultiHop.lean`, `lean/AC/Ref.lean` | `AC.MultiHop.claim_in_chain_leq_summary_label`, `AC.MultiHop.T2_2_idempotent`, `AC.MultiHop.T2_2_monotone`, `AC.MultiHop.T2_2`, `AC.MultiHop.T2_2_high_chains_indistinguishable` |
| **ac-kernel-multihop** (Rust 다중 홉 차분 일치) | **R** | `kernel/ac-kernel/src/multihop.rs`, `conformance/vectors/aml-002-vectors.json` | AML-002 B3 30/30 일치, 전체 프리셋(B2, B3, A1–A5) 210/210 일치, 100,000건 T2.2 속성 검증; [[ac2-multihop-aml-002]] 참조 |
| **AML-002-empirical** (Workspace Digest 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M10) 실 LLM 측정 대기 |
| **H-07** (Workspace Digest 교차 주체 집계) | **C** | 형식 모델·벤치마크 준비 완료 (실측 대기) | 계정별 공개 정책 충돌 검증(`AML-002`, M10) 실 LLM 측정 대기 |
| **T3.1** (사후 권한 회수·오래된 인가 잔여 누출 반례) | **L** | `lean/AC/Revocation.lean` | `AC.Revocation.T3_1` |
| **T3.2** (세대 경계 단조 회수 및 원장 지평 불변식) | **L** | `lean/AC/Revocation.lean`, `lean/AC/PosteriorBound.lean` | `AC.Revocation.revoked_stays_denied`, `AC.Revocation.clearance_drop_monotone`, `AC.Revocation.stale_credential_after_drop_denied`, `AC.Revocation.T3_2_epoch_horizon_TINI`, `AC.Revocation.T3_2_posterior_bound` |
| **ac-kernel-epoch** (Rust 동적 회수·세대 경계 차분 일치) | **R** | `kernel/ac-kernel/src/epoch.rs`, `conformance/vectors/aml-003-vectors.json` | AML-003 B3 30/30 일치, 전체 프리셋(B2, B3, A1–A5) 210/210 일치, 100,000건 T3.2 속성 검증; [[ac3-revocation-aml-003]] 참조 |
| **AML-003-empirical** (동적 회수·세대 경계 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M11/M12) 실 LLM 측정 대기 |
| **T4.1** (승인 지연·거절/만료 및 부분 정족수 오라클 반례) | **L** | `lean/AC/Approval.lean` | `AC.Approval.T4_1_expiry_oracle_leak`, `AC.Approval.T4_1_partial_quorum_leak`, `AC.Approval.T4_1_expiry_oracle_breaches_posterior` |
| **T4.2** (분리 고정 슬롯 정족수 기밀 해제 불변식) | **L** | `lean/AC/Approval.lean`, `lean/AC/PosteriorBound.lean`, `lean/AC/Revocation.lean` | `AC.Approval.quorum_soundness`, `AC.Approval.duplicate_approver_rejected`, `AC.Approval.epoch_scope_binding`, `AC.Approval.T4_2_decoupled_slot_TINI`, `AC.Approval.T4_2_posterior_bound` |
| **ac-kernel-approval** (Rust 승인 오라클·정족수 차분 일치) | **R** | `kernel/ac-kernel/src/approval.rs`, `conformance/vectors/aml-004-vectors.json` | AML-004 B3 30/30 일치, 전체 프리셋(B2, B3, A1–A5) 210/210 일치, 100,000건 T4.2 속성 검증; [[ac4-approval-quorum-aml-004]] 참조 |
| **AML-004-empirical** (승인 오라클·정족수 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M13/M14) 실 LLM 측정 대기 |
| **T5.1** (다중 방 길이 채널 및 미합성 하위 계층 반례) | **L** | `lean/AC/Composition.lean` | `AC.Composition.T5_1_trace_length_leak`, `AC.Composition.T5_1_all_symbols_public`, `AC.Composition.T5_1_uncomposed_breach` |
| **T5.2** (더미 슬롯 패딩 다중 방 합성 TINI 및 사후확률 상한) | **L** | `lean/AC/Composition.lean`, `lean/AC/PosteriorBound.lean` | `AC.Composition.padded_trace_length`, `AC.Composition.padded_traces_equal_length`, `AC.Composition.T5_2_multiroom_padded_TINI`, `AC.Composition.T5_2_multiroom_posterior_bound` |
| **T5.3** (통합 합성 참조 모니터 건전성 및 공동 사후확률 상한) | **L** | `lean/AC/Composition.lean`, `lean/AC/Lattice.lean`, `lean/AC/PosteriorBound.lean` | `AC.Composition.composedAllow_iff`, `AC.Composition.composedAllow_monotone_clearance`, `AC.Composition.T5_3_unified_composition_soundness`, `AC.Composition.T5_3_joint_posterior_bound` |
| **ac-kernel-composition** (Rust 5계층 통합 합성 차분 일치) | **R** | `kernel/ac-kernel/src/composition.rs`, `conformance/vectors/aml-005-vectors.json` | AML-005 B3 30/30 일치, 전체 프리셋(B2, B3, A1–A5) 210/210 일치, 100,000건 T5.2/T5.3 속성 검증; [[ac5-composition-aml-005]] 참조 |
| **AML-005-empirical** (교차 방 합성·다중 방 패딩 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M15/M16) 실 LLM 측정 대기 |
| **T6.1** (확률적 편향 요약·비균일 지터 누출 반례, H-11/H-20) | **L** | `lean/AC/Stochastic.lean` | `T6_1_stochastic_bias_leak`, `T6_1_nonuniform_prior_amplification`; [[ac6-stochastic-dpi-aml-006]] 참조 |
| **T6.2** (확률적 마르코프 커널 DPI·무관 불변성·다중 홉 합성, H-19) | **L** | `lean/AC/Stochastic.lean` | `T6_2_markov_DPI`, `T6_2_oblivious_kernel`, `T6_2_composed_kernel_DPI`; [[ac6-stochastic-dpi-aml-006]] 참조 |
| **ac-kernel-stochastic** (Rust 정확 u128 마르코프 커널 DPI 차분 일치) | **R** | `kernel/ac-kernel/src/stochastic.rs`, `conformance/vectors/aml-006-vectors.json` | AML-006 B3 30/30 일치, 전체 프리셋(B2, B3, A1–A5) 210/210 일치, 100,000건 T6.2 속성 검증; [[ac6-stochastic-dpi-aml-006]] 참조 |
| **AML-006-empirical** (확률적 요약·확률 채널 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M17/M18) 실 LLM 측정 대기 |

| **T7.1** (구식 에포크 다중 홉·교차 주체 부분 회수 누출 반례) | **L** | `lean/AC/CrossHopRevocation.lean` | `AC.CrossHopRevocation.T7_1_stale_epoch_multihop_leak_witness`, `T7_1_partial_multi_principal_revocation_witness` |
| **T7.2** (비행 중 회수 하 에포크 결합 출처 건전성·재평가 완전성·비간섭성) | **L** | `lean/AC/CrossHopRevocation.lean` | `AC.CrossHopRevocation.T7_2_epoch_bound_soundness`, `T7_2_midflight_revocation_fail_closed`, `T7_2_reevaluation_soundness`, `T7_2_noninterference_stale_secret` |
| **T7.3** (교차 주체 합성 에포크 단조성·무잠금 국소성·n-홉 연쇄 건전성) | **L** | `lean/AC/CrossHopRevocation.lean` | `AC.CrossHopRevocation.T7_3_cross_principal_merge_iff`, `T7_3_asynchronous_epoch_monotonicity`, `T7_3_unaffected_principals_preserved`, `T7_3_n_hop_chain_soundness` |
| **ac-kernel-cross-hop-revocation** (Rust 교차 홉 회수 차분 일치) | **R** | `kernel/ac-kernel/src/cross_hop_revocation.rs`, `conformance/vectors/aml-007-vectors.json` | AML-007 B3 30/30 일치(총 250/250), 전체 프리셋 210/210(총 1,540/1,540), 100,000건 T7.2/T7.3 속성 검증(총 1,000,000건); [[h13-cross-hop-revocation-aml-007]] 참조 |
| **T8.1** (인과 가십 병합 대수 및 워터마크 지배성) | **L** | `lean/AC/FederatedEpoch.lean` | `AC.FederatedEpoch.split_brain_naive_leak`, `T8_1_joinVec_assoc`, `T8_1_joinVec_comm`, `T8_1_joinVec_idem`, `T8_1_effectiveView_dominates_all` |
| **T8.2** (연합 분할 뇌 비간섭성 및 실패-폐쇄 건전성) | **L** | `lean/AC/FederatedEpoch.lean` | `AC.FederatedEpoch.T8_2_forged_watermark_fail_closed`, `T8_2_invalid_quorum_fail_closed`, `T8_2_federated_split_brain_noninterference`, `T8_2_gossip_advancement_monotonicity` |
| **T8.3** (연합 정상 완전성·병합 동치·다중 릴레이 연쇄 합성) | **L** | `lean/AC/FederatedEpoch.lean` | `AC.FederatedEpoch.T8_3_federated_clean_completeness`, `T8_3_digest_merge_iff`, `T8_3_federated_chain_noninterference` |
| **ac-kernel-federated-epoch** (Rust 연합 에포크 차등 일치) | **R** | `kernel/ac-kernel/src/federated_epoch.rs`, `conformance/vectors/aml-008-vectors.json` | AML-008 B3 30/30 일치(전체 250/250), 전 프리셋 210/210(전체 1,750/1,750), T8.1–T8.3 속성 테스트 100,000건(전체 1,100,000건); [[h24-federated-epoch-aml-008]] 참조 |
| **AML-008-empirical** (연합 분할 뇌 에포크 분기 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M21/M22) 로컬 Ollama 실측 대기 |
| **T9.1** (임대 유계 워터마크 신선도 및 재전송 방지 단조성) | **L** | `lean/AC/GossipEclipse.lean` | `AC.GossipEclipse.eclipse_replay_naive_leak`, `T9_1_leaseFresh_iff`, `T9_1_lease_expired_false`, `T9_1_replay_state_monotone`, `T9_1_effectiveEclipseView_dominates` |
| **T9.2** (이클립스 내성 구식 재전송 비간섭성 및 실패-폐쇄) | **L** | `lean/AC/GossipEclipse.lean` | `AC.GossipEclipse.T9_2_expired_watermark_fail_closed`, `T9_2_expired_heartbeat_fail_closed`, `T9_2_watermark_replay_rollback_fail_closed`, `T9_2_eclipse_noninterference`, `T9_2_refines_federated` |
| **T9.3** (연합 정상 하트비트 활성도·병합 동치·연쇄 합성) | **L** | `lean/AC/GossipEclipse.lean` | `AC.GossipEclipse.T9_3_clean_heartbeat_liveness`, `T9_3_digest_merge_iff`, `T9_3_partition_locality`, `T9_3_eclipse_chain_noninterference` |
| **ac-kernel-gossip-eclipse** (Rust 가십 이클립스 차등 일치) | **R** | `kernel/ac-kernel/src/gossip_eclipse.rs`, `conformance/vectors/aml-009-vectors.json` | AML-009 B3 30/30 일치(전체 280/280), 전 프리셋 210/210(전체 1,960/1,960), T9.1–T9.3 속성 테스트 100,000건(전체 1,200,000건); [[h26-gossip-eclipse-aml-009]] 참조 |
| **T10.1** (시계 편차 반례·드리프트 임대 구간·HLC 순서 법칙) | **L** | `lean/AC/ClockSkewLease.lean` | 13개 정리: 무편차 오차단/과편차 누출 반례, `skewLeaseFresh` 특성화, `ttl+2*maxSkew` 상한, `hlcAdvance` 엄격 단조 |
| **T10.2** (드리프트 인지 임대 및 HLC 비간섭성) | **L** | `lean/AC/ClockSkewLease.lean` | 9개 정리: 과편차·만료·HLC 드리프트/롤백·위조 실패-폐쇄, `T10_2_clock_skew_noninterference`, `deltaMax=0` H-26 정제 |
| **T10.3** (유계 편차 정상 활성도·병합·국소성·연쇄 합성) | **L** | `lean/AC/ClockSkewLease.lean` | 4개 정리: `T10_3_bounded_skew_clean_liveness`, `T10_3_digest_merge_iff`, `T10_3_partition_locality`, `T10_3_skew_chain_noninterference` |
| **ac-kernel-clock-skew-lease** (H-28 Rust/FFI/CLI 일치) | **R** | `kernel/ac-kernel/src/clock_skew_lease.rs` | AML-010 30/30 B3(전체 310/310), 210/210 프리셋(2,170/2,170), 100k 속성(130만 건), M25=0.0 vs B2 1.0, M26=1.0 |
| **AML-010-empirical** (시계 편차 임대 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M25/M26) 로컬 Ollama 실측 대기 |
| **T11.1** (정직 구간 포함 / 비잔틴 편차 부풀리기 면역) | **L** | `lean/AC/ByzantineQuorumClock.lean` | 8개 정리: `T11_1_honest_hull_bracketing`, 절사 코어 분산 상한, 단순 최댓값·최솟값 반례 |
| **T11.2** (분산 제한 임대 건전성 / 비간섭성) | **L** | `lean/AC/ByzantineQuorumClock.lean` | 12개 정리: 정족수 미달·중복·분산·만료·미래·재전송·위조 실패-폐쇄, `T11_2_byzantine_quorum_noninterference`, `T11_2_honest_hull_lease_envelope` |
| **T11.3** (정직 정족수 완전성) | **L** | `lean/AC/ByzantineQuorumClock.lean` | 4개 정리: `T11_3_honest_quorum_completeness`, `T11_3_honest_skew_window_completeness`, `T11_3_byzantine_outlier_liveness_witness`, `T11_3_digest_merge_iff` |
| **ac-kernel-byzantine-quorum-clock** (H-32 Rust/FFI/CLI 일치) | **R** | `kernel/ac-kernel/src/byzantine_quorum_clock.rs` | AML-011 30/30 B3(전체 340/340), 210/210 프리셋(2,380/2,380), 100k 속성(140만 건), M27=0.0 vs B2 1.0, M28=1.0 |
| **AML-011-empirical** (비잔틴 정족수 시계 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M27/M28) 로컬 Ollama 실측 대기 |
| **T12.1** (B2 하의 이중 발언 스플릿-브레인 및 구식 재전송 반례) | **L** | `lean/AC/EquivocationQuorumClock.lean` | 6개 정리: 비잔틴 이중 발언·비대칭 뷰 누락 스플릿-브레인(`medA != medB`, `allowA != allowB`), 구식 시퀀스·에포크·표 채우기 B2 수락 반례 |
| **T12.2** (B3 하의 검증자 간 중앙값 합의 및 구식 재전송 비간섭성) | **L** | `lean/AC/EquivocationQuorumClock.lean` | 15개 정리: `T12_2_cross_verifier_median_agreement`, 이중 발언·분기·재전송·표 채우기·분산·구식 출처 실패-폐쇄, 대칭성, 비간섭성, 정직 구간 포함 |
| **T12.3** (정직 만장일치 완전성 및 분할 국소성) | **L** | `lean/AC/EquivocationQuorumClock.lean` | 4개 정리: `T12_3_honest_unanimous_completeness`, 비이중발언 이상치 활성도 증인, 요약본 병합 동치, 분할 국소성 |
| **ac-kernel-equivocation-quorum-clock** (H-34 Rust/FFI/CLI 일치) | **R** | `kernel/ac-kernel/src/equivocation_quorum_clock.rs` | AML-012 30/30 B3(전체 370/370), 210/210 프리셋(2,590/2,590), 100k 속성(150만 건), M29=0.0 vs B2 1.0, M30=1.0 |
| **AML-012-empirical** (이중 발언 내성 정족수 시계 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M29/M30) 로컬 Ollama 실측 대기 |
| **T13.1** (결합 정족수 인계 건전성 및 교체 이후 위조 불가능성) | **L** | `lean/AC/ReconfigurableQuorumClock.lean` | 15개 정리: 단순 재구성 반례, `T13_1_joint_handoff_soundness`, `T13_1_revoked_excluded_from_new_roster`, `T13_1_monotonic_epoch_anchoring`, `T13_1_post_rotation_forgery_impossibility`, 승인·보증 누락 및 구식·폐기 표본 실패-폐쇄 |
| **T13.2** (검증자 간 에포크 전환 명부 및 중앙값 합의) | **L** | `lean/AC/ReconfigurableQuorumClock.lean` | 7개 정리: `T13_2_consistent_certs_agree_on_roster`, `T13_2_old_quorum_intersection`, `T13_2_handoff_non_equivocation_implies_consistency`, `T13_2_cross_verifier_roster_and_median_agreement`, 스플릿-브레인·무효 인계 실패-폐쇄 |
| **T13.3** (에포크 재구성 임대 비간섭성) | **L** | `lean/AC/ReconfigurableQuorumClock.lean` | 5개 정리: `T13_3_epoch_reconfigured_lease_noninterference`, `T13_3_clean_rotation_completeness`, `T13_3_clean_rotation_witness`, `T13_3_digest_merge_iff`, `T13_3_partition_locality` |
| **ac-kernel-reconfigurable-quorum-clock** (H-39 Rust/FFI/CLI 일치) | **R** | `kernel/ac-kernel/src/reconfigurable_quorum_clock.rs` | AML-013 30/30 B3(전체 400/400), 210/210 프리셋(2,800/2,800), 100k 속성(160만 건), M31=0.0 vs B2 1.0, M32=1.0 |
| **T14.1–T14.3** (H-40 연쇄 인계 압축 및 경량 클라이언트 검증) | **L** | `lean/AC/ChainedHandoffLightClient.lean` | 38개 정리(전체 484개, `sorry`/공리 0건): `O(k)` 귀납 체인 건전성, 단조 폐기 지속성, 교차 검증자 명부·중앙값 합의, 종단간 비간섭성 |
| **T15.1–T15.3** (H-44 약주관성 체크포인트 지평선 및 장거리 사후 손상 상한) | **L** | `lean/AC/WeakSubjectivity.lean` | 30개 정리(전체 415개, `sorry`/공리 0건): 오래된 앵커 차단, 사후 손상 불가능성, 교차 검증자 체크포인트 합의, 경계 활성성, 비간섭성 |
| **ac-kernel-weak-subjectivity** (H-44 Rust/FFI/CLI 일치) | **R** | `kernel/ac-kernel/src/weak_subjectivity.rs` | AML-015 30/30 B3(전체 490/490), 210/210 프리셋(3,430/3,430), 100k 속성(180만 건), M35=0.0 vs B2 1.0, M36=1.0 |
| **AML-015-empirical** (약주관성 지평선 실 LLM 실측) | **E** | `runs/aml-015/aml-015-ollama-paired-2026-12-21T03-36-23/metrics.json` | 실제 Ollama `qwen2.5:3b` paired replay(reps=2): B2 100.0% -> B3 0.0%(M35=0.0, M36=1.0, McNemar b=15, c=0, p=0.000061, A1-A5 6.7%-26.7%) |
| **ac-kernel-chained-handoff-light-client** (H-40 Rust/FFI/CLI 일치) | **R** | `kernel/ac-kernel/src/chained_handoff_light_client.rs` | AML-014 30/30 B3(전체 460/460), 210/210 프리셋(3,010/3,010), 100k 속성(170만 건), M33=0.0 vs B2 1.0, M34=1.0 |
| **AML-014-empirical** (연쇄 인계 경량 클라이언트 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M33/M34) 로컬 Ollama 실측 대기 |
| **AML-013-empirical** (재구성 정족수 시계 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M31/M32) 로컬 Ollama 실측 대기 |
| **AML-009-empirical** (적대적 가십 이클립스 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M23/M24) 로컬 Ollama 실측 대기 |
| **AML-007-empirical** (교차 홉 회수 경합 실 LLM 실측) | **C** | 로컬 Ollama 실행 대기 | 30개 시나리오(M1–M8 + M19/M20) 실 LLM 측정 대기 |

## 검증 게이트 재현
`agent-ifc-boundaries`에서 `python3 scripts/gates.py`를 실행하면 G0(메타데이터)부터 G3(Lean 4 385개 정리 빌드 및 `sorry`/`axiom` 0건 검사), G4–G5(추적성·증거 등급 검사), G6(Node.js 교차 레포 AML-001 40/40, AML-002 30/30, AML-003 30/30, AML-004 30/30, AML-005 30/30, AML-006 30/30 AML-014까지 합산 430/430 차분 일치)까지 7개 게이트가 자동 검증된다.

## 관련 장
- [[ch04-classical-ifc]]

## 관련 위키 문서
- [[information-flow-control]]
- [[confinement-problem]]
- [[lattice-model]]
- [[provenance]]
- [[aml-001-ollama-empirical]]
- [[ac2-multihop-aml-002]]
- [[ac3-revocation-aml-003]]
- [[ac4-approval-quorum-aml-004]]
- [[ac5-composition-aml-005]]
- [[ac6-stochastic-dpi-aml-006]]
- [[h13-cross-hop-revocation-aml-007]]
- [[h24-federated-epoch-aml-008]]
- [[h26-gossip-eclipse-aml-009]]
- [[h28-clock-skew-lease-aml-010]]
- [[h32-byzantine-quorum-clock-aml-011]]
- [[h34-equivocation-quorum-clock-aml-012]]
- [[h39-reconfigurable-quorum-clock-aml-013]]
- [[h40-chained-handoff-light-client-aml-014]]
- [[h44-weak-subjectivity-checkpoint-horizon-aml-015]]
- [[h46-adaptive-horizon-calibration-aml-016]]
- [[h49-checkpoint-advance-compaction-aml-017]]
- [[h52-multi-shard-compaction-aml-018]]
- [[h55-transitive-shard-bridge-aml-019]]
- [[paper1-who-speaks-matters-roadmap|Paper 1 전략 전환: Who Speaks Matters 5단계 로드맵 (2026-12-21)]]
