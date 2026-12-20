# BotArk PeerSync 실측 노트 (공개 저장소 qybaihe/botark)

- 조회: 2026-12-20 17시대 (KST), GitHub REST API(공개 저장소, 비로그인 읽기) + raw 문서
- 저장소: https://github.com/qybaihe/botark (공개, MIT). 포크 `Kairose-master/botark`의 비공개/내부 코드는 조회·인용하지 않았다.
- 원칙: 아래 내용은 Issue/PR 본문·코멘트·RFC 문서에 **실제로 적힌 것만** 옮겼다. 원문 파일 경로는 공개 저장소에 이미 공개된 것만 적었다. 비공개 저장소는 열지 않았다.
- 원자료 사본: `research/raw/botark_*.json`, `research/raw/botark_rfc.md`

## 0. 한눈에 보기

| 번호 | 종류 | 제목 | 상태 (조회 시점) | 시각 (KST) |
|---|---|---|---|---|
| [#175](https://github.com/qybaihe/botark/issues/175) | Issue | BotArk-to-BotArk (Account-to-Account) Messaging & Cross-Instance Agent Collaboration | closed | 생성 2026-12-19 21:23 |
| [#180](https://github.com/qybaihe/botark/pull/180) | PR | docs(peer-sync): add PeerSync RFC design draft (#175) | merged | 병합 2026-12-19 23:06 |
| [#195](https://github.com/qybaihe/botark/issues/195) | Issue | PeerSync group rooms: design questions and the product direction I have in mind | closed | 생성 2026-12-20 00:18, 종료 14:39 |
| [#212](https://github.com/qybaihe/botark/pull/212) | PR | refactor(crypto): move Muse Noise XX into src/main/crypto/noise | merged | 병합 2026-12-20 13:35 |
| [#214](https://github.com/qybaihe/botark/pull/214) | PR | feat(crypto): add persistent static-key injection, destroy() zeroization, and nonce ceiling to Noise XX | merged | 병합 2026-12-20 16:01 |
| [#217](https://github.com/qybaihe/botark/pull/217) | PR | feat(peersync): add local identity, invite pairing, and pinned peer store | **open (미병합)** | 생성 2026-12-20 16:31 |

관련 RFC 문서: [`docs/peer-sync/README.md`](https://github.com/qybaihe/botark/blob/main/docs/peer-sync/README.md) (PR #180으로 병합, "design draft, No runtime code").

## 1. Issue #195 — 그룹 방 설계 질문과 제품 방향

작성자 Kairose-master(장진우). 세 가지 질문:
1. **교차 계정/교차 인스턴스 기밀성·권한 모델**: 서로 다른 계정의 봇이 한 공유 방에 있을 때, 봇이 소유자 기기의 로컬·비공개 맥락을 읽고 다른 사람이 보는 외부 방에 쓸 위험. 논의 옵션으로 (a) 방별 스코프, (b) 읽기/쓰기 taint 분리, (c) 소유자 승인 게이트, (d) Bell-LaPadula식 "no write down" + 소유자 승인 기밀 해제를 제시.
2. PR 2a-i 범위(순수 이동 vs 작은 추가 포함).
3. 구현 순서: A(단일 계정 멀티봇 방 UX 먼저) vs B(피어 전송을 처음부터 병행).

제품 방향: WeChat식 공유 정보 방. 여러 사람과 각자의 봇이 한 UI에 참여하고, 봇은 소유자 이름으로 표시(`Alice's Bot`, `〇〇의 봇`). 봇 수·소유자 수에 인위적 상한 없음. **각 봇은 자기 소유자 기기에서 로컬로만 실행되고, 피어 사이에는 소유자 서명 로스터와 응답 프레임만 오간다.** 포크 프로토타입 데모(두 계정, 중국어 UI)를 첨부.

메인테이너(qybaihe) 답변 요지 — **"자유 형식 LLM 텍스트에 Bell-LaPadula 라벨을 강제하려 하기보다 default-deny + isolated sessions + explicit outbound owner gates"**:
- **기본값은 격리된 무맥락 세션**: 피어 방에서 봇이 돌 때 로컬 메모리·이전 대화·로컬 파일/MCP 도구·워크스페이스 포털이 없는 새 세션에서 시작. 전용 피어 방 러너(기존 방 경로를 쓰지 않음)가 들어오는 피어 텍스트를 신뢰하지 않는 인용 데이터로 취급하고, 줄 첫머리의 `[TOOL]`/`[HANDOFF]`/`[FINAL]` 마커를 이스케이프.
- **단방향 taint**: 원격 내용은 신뢰된 로컬 입력이 되지 않음. 구조적 경계를 메인 프로세스에 둠(브랜드된 tainted 타입).
- **PR 3b의 발신 소유자 승인 게이트**: "LLM은 생성한 문장이 비공개 맥락을 누설하는지 스스로 신뢰성 있게 분류할 수 없다." 교차 계정 봇 응답의 첫 버전은 소유자가 피어 방으로 나가는 응답을 승인(최소한 로컬 맥락이 관여할 때). 이후 방별 맥락 스코프를 opt-in으로 넣는다면 첨부된 출처를 보내기 전에 소유자에게 명시적으로 보여 줌.
- 2a-i는 동작 변경 없는 순수 이동, 영속 정적 키 주입·`destroy()` 키 제로화·nonce 한도 재핸드셰이크는 2a-ii로.
- 순서는 A + 암호 기반 작업 병행: 2a-i → 2a-ii → 2b(직접 LAN/Tailscale 사람 전용 DM) → 3a/3b(다중 소유자 방 + 소유자 승인 봇 디스패치).

## 2. PR #212 — PeerSync PR 2a-i (병합됨)

- Muse의 Noise 구현을 `src/main/crypto/noise/`로 **동작 변경 없이 그대로 이동**. 재수출 래퍼로 Muse 호출부 유지.
- 빈 prologue의 `Noise_XX_25519_AESGCM_SHA256` 트랜스크립트 벡터가 바이트 단위로 동일함을 고정하는 테스트 추가.
- 메인테이너 병합 코멘트: 이동된 파일이 원본과 바이트 동일, 고정 벡터가 사양대로 독립 구현한 initiator/responder 계산과 일치함을 확인.

## 3. PR #214 — PeerSync PR 2a-ii 암호 강화 (병합됨)

- **영속 정적 키 주입 + `NoiseXXResponder`**: 호출자가 준 영속 X25519 정적 키(길이·타입·공개/개인 일치 검증)를 받음. 주입 키는 생성 시 복사하므로 `destroy()`가 호출자의 장기 보관 키를 건드리지 않음. 기존 무인자 생성과 Muse 재수출은 하위 호환, 벡터 동일.
- **`destroy()` 키 제로화**: 정적/임시 스칼라, 체이닝 키, DH 공유 비밀, HKDF 임시값, 암호 키를 0으로 채움(멱등). `split()`은 독립 전송 암호 사본을 돌려줘 핸드셰이크 파기가 활성 전송 암호를 지우지 않음. 파기 후 호출은 fail-closed.
- **nonce 상한·재핸드셰이크 신호**: 하드 상한 `2^32`, 기본 `rehandshakeAt = 2^32 − 2^16`. 상한 도달 시 증가 없이 예외 → 카운터 순환/재사용 방지.
- 범위 밖(명시): 전송/프로토콜(2b), 격리 피어 세션·taint·소유자 승인 게이트(3a/3b).
- 병합 후 메인테이너가 비차단 후속 과제(오류 경로 destroy, 임시 버퍼 제로화, 추가 회귀 테스트)를 남김.

## 4. PR #217 — 로컬 신원, 초대 페어링, 고정 피어 저장소 (**열림, 미병합**)

`src/main/peersync/` 아래 추가 전용.
- **로컬 신원**: 영속 X25519 정적 키쌍. `peerId` = `base64url(SHA-256("botark-peer-v1" || 0x00 || staticPublicKey))` (패딩 없음). 비밀은 주입된 secret box(운영에서는 OS 키체인 기반 safeStorage)로 저장, 평문·Linux `basic_text`·키체인 부재 시 거부(fail-closed). 0600 원자적 쓰기. 손상·미지원 버전이면 예외, 키를 덮어쓰거나 새로 만들지 않음.
- **초대 페어링**: `botark://peer-invite?v=1&pk&nonce&iat&exp[&label][&ep]`, 수명 1초~10분(+60초 시계 오차). 비정규 공개키(high bit), 0 및 저위수(low-order) Curve25519 점, 제어/bidi 문자 거부. 엔드포인트는 사설·링크로컬·Tailscale `100.64/10`·ULA·`*.local`·`*.ts.net` 등으로 제한(루프백·공인 IP 거부, 최대 8개). `InviteReplayGuard`가 nonce 해시를 보관해 재사용 방지.
- **고정 피어 저장소**: `peerId`별 불변 정적 공개키 고정. 키 고정 충돌, 폐기된 피어의 조용한 재페어링 거부. 검사 통과 후에만 초대 소모.
- 범위 밖: 소켓, 전송, IPC, UI, 다중 소유자 방/봇 디스패치(2b, 3a/3b).

## 5. RFC(#180, `docs/peer-sync/README.md`)에 설계로만 적힌 것 — 아직 구현 PR 없음

아래는 **설계 문서상의 계획**이며, 조회 시점에 구현된 코드로 확인된 것이 아니다.
- 핸드셰이크 패턴: RFC는 `Noise_IKpsk2_25519_AESGCM_SHA256`(초대 비밀을 PSK로) 사용을 결정했고, 키 없는 짧은 코드라면 `Noise_XX + SAS`라고 적었다. 반면 구현된 공유 모듈(#212/#214)은 Muse의 **Noise XX** 기반이고, #217의 초대는 정적 공개키를 담는다. → 책에 쓸 때는 "XX 기반 공유 암호 모듈 + RFC상 IKpsk2 계획"으로 구분해 서술.
- 키 분리: 한 vault 시드에서 도메인 분리 HKDF로 X25519(Noise 정적 키)와 Ed25519(RoomRoster, BotCert, 봇 응답 서명)를 유도.
- **소유자 서명 로스터**: PR 3a `RoomRoster` — 관리자(admin) Ed25519 서명, `epoch`, `prevHash`, 봇 포함 참가자 최대 16. 한 epoch에 서로 다른 로스터 두 개는 equivocation으로 보고 첫 것을 유지, 충돌 표시.
- **소유자 서명 봇 인증서**: PR 3b `BotCert` — 봇 키 없음. 소유자가 인증서와 각 응답을 Ed25519로 서명. 스코프 `room.reply`만, 만료 ≤ 30일.
- 작성자 서명: 전달되는 방/봇 프레임마다 원 작성자의 Ed25519 서명.
- **루프 방지**: PR 3b에 "Hop count, replies per hour, and a byte budget apply", 원격 메시지는 실행을 시작하지 않음("A remote message does not start a run"), 기본 호출자는 소유자. → **핑퐁(봇 간 무한 왕복) 방지는 RFC의 설계 항목(홉 수·시간당 응답 수·바이트 예산)으로만 존재**하며, #195/#212/#214/#217 본문에는 루프 방지 구현이 없다.
- 피어 방 격리·구조적 taint: RFC P1 게이트 1 — JSON `tainted: true` 플래그는 강제 경계가 아니며, 메인 프로세스 ingest가 브랜드 타입을 돌려주고 원격 텍스트는 인용 데이터로 취급.
- 전송: 직접 LAN/Tailscale WebSocket, 선택적 상태 비저장 릴레이(암호문만), 재연결 시 고정 정적 키 확인, 영속 idempotency id, 폐기 tombstone.

## 6. 책에서 쓸 때의 서술 규칙

1. "구현됨"과 "설계됨"을 구분한다: 구현·병합 = #212, #214 / 구현·리뷰 중 = #217 / 설계 = RFC #180, #195 합의.
2. 소유자 서명 로스터, BotCert, 홉 수·응답 수·바이트 예산 기반 루프 방지는 **설계 단계**로 표기한다.
3. 메인테이너 권고("BLP 라벨을 자유 텍스트에 강제하기보다 default-deny + 격리 세션 + 발신 승인 게이트")는 시드 원문의 BLP 논지를 현실적으로 보정하는 근거로 인용한다 — BLP의 한계(문장 단위 영향 추적 불가)와 연결.
4. 포크 프로토타입·데모는 #195에 링크된 공개 릴리스만 언급하고, 포크 내부 코드는 인용하지 않는다.
