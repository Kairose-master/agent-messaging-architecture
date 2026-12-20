# 『에이전트 메시징 아키텍처』 / *Agent Messaging Architecture* — 전체 목차·위키 구조·도식 설계

- 작성: 2026-12-20 (KST), 1단계 산출물
- 근거 문헌: `research/bibliography.json`, `research/verified_papers.md` (실측 검증 56건)
- 사례 근거: `research/botark_peersync_notes.md`
- 인용 키는 bibliography 키를 그대로 쓴다. 본문에서는 장별 번호 `[n]`으로 렌더링하고 하단 참고문헌·`/references/` 페이지로 연결한다.

## 0. 책의 중심 논지

> 오케스트레이션이 '한 사람의 손발을 늘리는 기술'이라면, 에이전틱 메시징은 '서로 다른 사람과 조직의 맥락을 왜곡 없이 동기화하는 통신 계층'이다. 신뢰 경계가 다른 에이전트들이 한 공간에서 대화하기 시작하면, 병목은 모델 성능이 아니라 **권한과 정보 흐름 제어**가 된다.

책은 이 논지를 (1) 문제 진단 → (2) 고전 IFC 이론 → (3) LLM 에이전트에서의 재해석 → (4) 감사·기밀 해제 → (5) 프로토콜·암호 신원 → (6) 실전 사례 → (7) 설계 원칙·미해결 과제 순서로 전개한다. 시드 원문의 BLP 주장은 그대로 되풀이하지 않고, BotArk 메인테이너의 권고("자유 형식 LLM 텍스트에 BLP 라벨을 강제하기보다 default-deny + 격리 세션 + 발신 소유자 승인 게이트")와 BLP의 현실적 한계를 함께 다뤄 균형 있게 논증한다.

---

## 1. 장 구성 (9장 + 앞/뒤 부속)

### 머리말 / Preface — slug `preface`
- 이 책을 쓴 이유(2026-12-19 아티클), 독자(시스템·보안 엔지니어, 멀티에이전트 연구자), 표기법, 검증 원칙(출처 실측).

### 1장. 오케스트레이션 이후: 단일 주체에서 다중 주체로
**EN:** Chapter 1. After Orchestration: From Single-Principal to Multi-Principal Agents — slug `ch01-after-orchestration`
- **핵심 테제:** 오늘날의 멀티에이전트는 대부분 한 사람이 여러 서브에이전트를 지휘하는 '단일 주체 오케스트레이션'이며, 이 단계는 상향 평준화되고 있다. 다음 문제는 서로 다른 소유자의 에이전트 간 통신이다.
- **절:**
  1.1 단일 주체 오케스트레이션의 정의와 성과
  1.2 상향 평준화: 파이프라인·역할 분담이 기본기가 되다
  1.3 '주체(principal)'의 재정의 — 소유자, 조직, 신뢰 경계
  1.4 다중 주체 위험의 지형도
  1.5 이 책의 질문: 누가, 누구의 권한으로, 무엇을 읽고 무엇을 쓰는가
- **문헌:** `brooks1975`, `conway1968`, `hammond2025`, `cemri2025`, `ehtesham2025`
- **도식:** **D1** 단일 주체 오케스트레이션 vs 에이전틱 메시징 토폴로지

### 2장. 협업의 병목과 AI Slop: 정보 왜곡의 연쇄
**EN:** Chapter 2. Collaboration Bottlenecks and AI Slop: The Cascade of Information Distortion — slug `ch02-bottlenecks-and-slop`
- **핵심 테제:** 생산 도구는 빨라졌지만 사람 사이의 맥락 동기화 비용은 거의 줄지 않았고, '한 명이 만들어 던지는 AI' 구조는 검증되지 않은 산출물과 요약의 재요약을 낳아 조직의 신호 대 잡음비를 떨어뜨린다.
- **절:**
  2.1 커뮤니케이션 경로와 조직 구조 (Brooks, Conway)
  2.2 분산 팀의 공유 지식과 조정 비용
  2.3 이메일·비동기 커뮤니케이션의 과부하
  2.4 AI Slop의 개념과 비용 비대칭(생성 비용 vs 검토 비용)
  2.5 재귀적 생성과 모델 붕괴 — 그리고 반론
  2.6 멀티에이전트 실패 모드와 조작된 지식의 확산
  2.7 요약본 회귀: A→B→C로 넘어가며 사라지는 제약 조건
- **문헌:** `brooks1975`, `conway1968`, `espinosa2007`, `whittaker1996`, `dabbish2006`, `kooti2015`, `kommers2026`, `shumailov2024`, `shumailov2023`, `gerstgrasser2024`, `cemri2025`, `ju2026`
- **도식:** **D2** AI Slop 정보 왜곡 연쇄

### 3장. 왜 이메일·인박스 모델로는 부족한가
**EN:** Chapter 3. Why the Email/Inbox Model Is Not Enough — slug `ch03-limits-of-inbox-model`
- **핵심 테제:** 이메일은 사람을 위한 비동기 자유 텍스트 채널이며, 권한 경계·출처 증명·구조화된 의도 표현이 없어 에이전트 간 통신의 신뢰 경계 문제를 풀지 못한다.
- **절:**
  3.1 인박스 모델의 장점(비동기, 보편성)과 에이전트에 대한 함의
  3.2 권한 경계의 부재: 받은 메시지가 곧 지시가 되는 구조
  3.3 간접 프롬프트 인젝션: 외부 콘텐츠가 명령이 될 때
  3.4 요약본 회귀와 출처 소실
  3.5 에이전트 통신 언어의 선례: KQML, FIPA ACL — 의미론은 있었지만 신뢰 경계는 없었다
  3.6 요구사항 정리: 에이전틱 메시징이 갖춰야 할 속성
- **문헌:** `whittaker1996`, `dabbish2006`, `kooti2015`, `greshake2023`, `liu2024`, `finin1994`, `fipa2002`, `labrou1999`
- **도식:** (선택) D2의 변형 없이 표로 비교 — 이메일 / 단일 주체 오케스트레이션 / 에이전틱 메시징 속성 비교표

### 4장. 고전 정보 흐름 제어의 부활
**EN:** Chapter 4. The Return of Classical Information Flow Control — slug `ch04-classical-ifc`
- **핵심 테제:** 기밀성과 무결성은 '누가 접근하는가'가 아니라 '정보가 어디로 흐르는가'의 문제이며, BLP·Biba·격자·DIFC·OS 수준 IFC는 에이전트 런타임에 다시 필요한 어휘를 제공한다.
- **절:**
  4.1 접근 제어 vs 정보 흐름 제어
  4.2 Bell-LaPadula: 단순 보안 속성과 ★-속성(No Write Down)
  4.3 격자와 레이블 (Denning)
  4.4 Biba 무결성: No Read Down / No Write Up의 쌍대성
  4.5 봉쇄 문제 (Lampson)
  4.6 분산 정보 흐름 제어(DIFC)와 분산 레이블 모델
  4.7 언어 기반 IFC와 taint
  4.8 OS 수준 DIFC: Asbestos, HiStar, Flume
- **문헌:** `bell1976`, `denning1976`, `biba1977`, `lampson1973`, `myers1997`, `myers2000`, `sabelfeld2003`, `efstathopoulos2005`, `zeldovich2006`, `krohn2007`
- **도식:** **D3**의 좌측 절반(BLP/Biba 격자)을 이 장에서 먼저 제시하고, 5장에서 전체 D3로 확장

### 5장. LLM 에이전트에서의 정보 흐름: 인젝션, 격리, 세션 분리
**EN:** Chapter 5. Information Flow in LLM Agents: Injection, Isolation, and Session Separation — slug `ch05-ifc-for-llm-agents`
- **핵심 테제:** 프롬프트에 "기밀은 말하지 마"라고 적는 것은 보안이 아니다. 신뢰할 수 없는 입력과 권한 있는 행동을 구조적으로 분리하고, 읽기 세션과 쓰기 세션을 나누며, 레이블·권한 정책을 런타임이 강제해야 한다.
- **절:**
  5.1 간접 프롬프트 인젝션의 형식화
  5.2 Dual LLM 패턴: 권한 있는 LLM과 격리된 LLM
  5.3 설계 패턴 목록과 그 보장 범위
  5.4 실행 격리: IsolateGPT(구 SecGPT)
  5.5 능력·권한 제어: CaMeL, Progent
  5.6 IFC 기반 방어: FIDES, RTBAS
  5.7 읽기 세션과 쓰기 세션의 분리
  5.8 평가 환경: AgentDojo
  5.9 BLP를 LLM 텍스트에 적용할 때의 한계
- **문헌:** `greshake2023`, `liu2024`, `willison2023`, `beurer2025`, `wu2025`, `debenedetti2025`, `shi2025`, `costa2025`, `zhong2025`, `debenedetti2024`, `garby2026`, `sabelfeld2003`
- **도식:** **D3** BLP/Biba + 읽기·쓰기 세션 분리 + T2 기밀 해제 게이트 (전체)

### 6장. 기밀 해제와 감사 가능한 인과 로그
**EN:** Chapter 6. Declassification and Auditable Causal Logs — slug `ch06-declassification-and-causal-logs`
- **핵심 테제:** 완전한 비간섭은 협업을 불가능하게 하므로 명시적 기밀 해제가 필요하며, 문장 단위 영향 추적이 어려운 LLM에서는 사전 차단만으로 부족하다. 사후에 무엇이 무엇을 근거로 생성·전송됐는지 재구성할 수 있는 감사 가능한 인과 로그와 격리된 피어 방 컨텍스트가 현실적 보완책이다.
- **절:**
  6.1 기밀 해제의 차원: 무엇·누가·어디서·언제 (Sabelfeld & Sands)
  6.2 소유자 승인 게이트(T2)를 기밀 해제로 보기
  6.3 출처(provenance)와 전 시스템 감사 로그: CamFlow
  6.4 에이전트 실행 출처와 리플레이
  6.5 감사 가능한 컨텍스트 윈도우 로그의 레코드 모델(개념 수준)
  6.6 격리된 피어 방 컨텍스트: 기본값 무맥락 세션
  6.7 사전 강제와 사후 감사의 결합
- **문헌:** `sabelfeld2009`, `pasquier2017`, `sequeira2026`, `shah2026`, `costa2025`, `myers2000`, `botark_i195`, `botark_rfc`
- **도식:** **D4** 감사 가능한 인과 로그 & 피어 방 격리

### 7장. 전송과 신원: 암호학적 귀속과 루프 방지
**EN:** Chapter 7. Transport and Identity: Cryptographic Attribution and Loop Prevention — slug `ch07-transport-and-identity`
- **핵심 테제:** "어떤 봇이 어떤 주인의 권한 아래 발화했는가"는 서명이 아니라 **검증 가능한 키 결합과 소유자 서명 체인**으로 답해야 하며, 자율 봇이 서로 응답하는 환경에서는 루프 방지가 프로토콜 속성으로 들어가야 한다.
- **절:**
  7.1 Noise 프레임워크와 XX 패턴
  7.2 종단 간 메시징의 계보: Double Ratchet, MLS
  7.3 분산 신원: DIDComm, ANP(DID:WBA)
  7.4 에이전트 상호운용 프로토콜: MCP, A2A — 무엇을 표현하고 무엇을 표현하지 못하는가
  7.5 소유자 서명 로스터와 봇 인증서(설계)
  7.6 봇 간 핑퐁 루프 방지: 홉 수, 시간당 응답 수, 바이트 예산(설계)
  7.7 재전송·재생 공격과 idempotency
- **문헌:** `perrin2018`, `perrin2025`, `barnes2023`, `didcomm`, `anp`, `mcp`, `a2a`, `ehtesham2025`, `finin1994`, `fipa2002`, `botark_pr212`, `botark_pr214`, `botark_pr217`, `botark_rfc`
- **도식:** **D5** Noise XX + 소유자 서명 로스터 핸드셰이크 & 봇 루프 방지 상태머신

### 8장. 사례 연구: BotArk PeerSync와 범용 AI 게이트웨이 패턴
**EN:** Chapter 8. Case Study: BotArk PeerSync and General AI Gateway Patterns — slug `ch08-case-study-peersync`
- **핵심 테제:** 공개된 설계 논의와 단계적 구현은 앞 장들의 원칙이 실제 제품에서 어떻게 '기본 거부, 격리 세션, 소유자 승인'으로 구체화되는지 보여 준다.
- **절:**
  8.1 배경: 계정 간 메시징 제안(#175)과 RFC(#180)
  8.2 다중 소유자 방의 기밀성 논의(#195)와 메인테이너 권고
  8.3 암호 기반: Noise XX 공유 모듈(#212), 키 주입·제로화·nonce 상한(#214)
  8.4 신원·초대·고정 피어 저장소(#217, 리뷰 중)
  8.5 설계 단계: 로스터, BotCert, 격리 러너, 루프 방지
  8.6 범용 AI 게이트웨이의 공개 가능한 패턴: T2 승인 게이트, 읽기·쓰기 세션 분리, 감사 가능한 인과 로그 (개념 수준만, 비공개 코드·경로·키 인용 없음)
  8.7 설계와 구현의 간극에서 배운 것
- **문헌:** `botark_i175`, `botark_pr180`, `botark_rfc`, `botark_i195`, `botark_pr212`, `botark_pr214`, `botark_pr217`, `perrin2018`, `sabelfeld2009`, `costa2025`
- **도식:** **D6** PeerSync 단계별 아키텍처(설계/구현 상태 구분) — D4·D5의 사례 적용판

### 9장. 설계 원칙과 미해결 과제
**EN:** Chapter 9. Design Principles and Open Problems — slug `ch09-principles-and-open-problems`
- **핵심 테제:** 에이전틱 메시징의 기반은 프롬프트 요령이 아니라 검증 가능한 경계다. 다만 LLM 출력에 대한 정보 흐름 추적, 기밀 해제 정책의 사용성, 다중 소유자 감사는 아직 열린 문제다.
- **절:**
  9.1 설계 원칙 10가지(기본 거부, 무맥락 세션 기본값, 단방향 taint, 읽기·쓰기 분리, 명시적 기밀 해제, 소유자 서명 귀속, 감사 가능성, 루프 예산, fail-closed 키 관리, 설계/구현 구분)
  9.2 미해결 과제: 문장 단위 영향 추적, 의미 기반 taint의 신뢰도, 승인 피로
  9.3 표준화 동향과 거버넌스 공백
  9.4 결론: 오케스트레이션은 기본기, 승부처는 메시징
- **문헌:** `hammond2025`, `beurer2025`, `costa2025`, `sabelfeld2009`, `ehtesham2025`, `garby2026`
- **도식:** 없음(원칙 요약 표)

### 부속
- 참고문헌 / References — slug `references`
- 용어집 / Glossary — slug `glossary` (아래 위키 용어 문서의 색인)
- 도식 모음 / Figures — slug `figures`

---

## 2. 도식 명세 (커스텀 SVG 6개)

공통 규칙: 외부 이미지·AI 생성 이미지 없이 손으로 작성한 SVG. 텍스트는 SVG 안의 `<text>`로 두어 KO/EN 두 벌을 생성(같은 좌표, 라벨만 교체). 색은 신뢰 경계(파랑=로컬/높음, 주황=외부/낮음, 빨강=차단, 초록=승인)로 일관. 흑백 인쇄에서도 선 스타일(실선/점선)로 구분 가능하게.

| ID | 파일(KO/EN) | 배치 | 내용 |
|---|---|---|---|
| D1 | `figures/d1-topology.ko.svg` / `.en.svg` | 1장 | 왼쪽: 한 소유자 → 오케스트레이터 → 서브에이전트 트리. 오른쪽: 소유자 A·B·C 각각의 로컬 에이전트가 공유 방에 연결되고, 소유자 경계(점선 박스)가 기기별로 그려짐. |
| D2 | `figures/d2-slop-cascade.*.svg` | 2장 | 원본 맥락(제약 조건 목록 포함) → A의 AI 요약 → B의 AI 재해석 → C 전달. 단계마다 소실되는 제약 조건을 흐려지는 블록으로 표시하고, 옆에 '생성 비용↓ / 검토 비용↑' 축. 하단에 모델 붕괴 연구(`shumailov2024`)와의 유비를 '비유'로 명시(동일 현상 주장 금지). |
| D3 | `figures/d3-blp-biba-sessions.*.svg` | 4·5장 | 세로축 보안 등급 High(로컬 기밀)/Low(외부 방). 읽기 세션은 High를 읽을 수 있으나 Low로 쓰기 불가(★-속성, 빨간 X). 외부 방 입력은 낮은 무결성으로 표시되어 고권한 도구·메모리로 흐르지 못함(Biba). 쓰기 세션은 무맥락에서 시작. High→Low 경로는 T2 소유자 승인(기밀 해제) 게이트를 통과할 때만 열림. |
| D4 | `figures/d4-causal-log-peer-room.*.svg` | 6·8장 | 피어 방 격리 세션(로컬 메모리·파일·도구 없음)과 로컬 작업 세션을 분리. 각 이벤트(수신, 읽은 출처, 생성, 승인, 전송)를 노드로, 인과 관계를 화살표로 연결한 로그 체인. 사후 리플레이 화살표. RFC의 구조적 taint 경계(메인 프로세스 ingest)를 표시. |
| D5 | `figures/d5-noise-roster-loop.*.svg` | 7·8장 | 위: 두 피어 사이 Noise XX 3-메시지 핸드셰이크(`→ e`, `← e, ee, s, es`, `→ s, se`)와 정적 키 고정. 아래: 소유자 키 → 로스터/BotCert → 봇 응답 서명 체인(**설계 단계** 배지). 오른쪽: 루프 방지 상태머신(수신 → 소유자 호출 여부 → 홉/시간당 응답/바이트 예산 확인 → 승인 대기 → 전송 / 예산 초과 시 중단). |
| D6 | `figures/d6-peersync-layers.*.svg` | 8장 | PeerSync 계층: 암호(2a-i 병합, 2a-ii 병합) → 신원·초대·피어 저장소(#217 열림) → 전송(2b 설계) → 방·로스터(3a 설계) → 봇 디스패치·승인(3b 설계). 상태별 색/배지. |

---

## 3. 바이링구얼 위키(Wiki) 멀티페이지 구조

### 3.1 URL 원칙
- 한국어판은 `/ko/…`, 영어판은 `/en/…`. 루트 `/`는 브라우저 언어에 따라 `/ko/` 또는 `/en/`로 안내하는 랜딩(JS 없이 `<meta>` + 링크 두 개).
- **같은 문서는 언어만 다르고 경로(slug)가 동일**하다: `/ko/<path>` ↔ `/en/<path>`. 언어 전환은 현재 경로에서 접두어만 바꾼다.
- 모든 페이지 상단 메뉴바에 `English / 한국어` 전환 링크. 현재 언어는 굵게, 반대 언어는 대응 URL로 링크.
- 각 페이지 `<head>`에 `hreflang="ko"`, `hreflang="en"`, `hreflang="x-default"` 대체 링크.
- 디렉터리형 URL(`…/ch01-after-orchestration/`)로 생성해 GitHub Pages에서 확장자 없이 접근.

### 3.2 상단 메뉴바
`[책 제목] · 목차 · 장(이전/다음) · 위키(용어) · 도식 · 참고문헌 · English / 한국어`
좌측 사이드바: 장 목록 + 위키 용어 분류.

### 3.3 페이지 목록과 1:1 매핑

| 종류 | KO 경로 | EN 경로 | 제목 KO | Title EN |
|---|---|---|---|---|
| 홈 | `/ko/` | `/en/` | 에이전트 메시징 아키텍처 | Agent Messaging Architecture |
| 머리말 | `/ko/preface/` | `/en/preface/` | 머리말 | Preface |
| 1장 | `/ko/ch01-after-orchestration/` | `/en/ch01-after-orchestration/` | 오케스트레이션 이후: 단일 주체에서 다중 주체로 | After Orchestration: From Single-Principal to Multi-Principal Agents |
| 2장 | `/ko/ch02-bottlenecks-and-slop/` | `/en/ch02-bottlenecks-and-slop/` | 협업의 병목과 AI Slop: 정보 왜곡의 연쇄 | Collaboration Bottlenecks and AI Slop: The Cascade of Information Distortion |
| 3장 | `/ko/ch03-limits-of-inbox-model/` | `/en/ch03-limits-of-inbox-model/` | 왜 이메일·인박스 모델로는 부족한가 | Why the Email/Inbox Model Is Not Enough |
| 4장 | `/ko/ch04-classical-ifc/` | `/en/ch04-classical-ifc/` | 고전 정보 흐름 제어의 부활 | The Return of Classical Information Flow Control |
| 5장 | `/ko/ch05-ifc-for-llm-agents/` | `/en/ch05-ifc-for-llm-agents/` | LLM 에이전트에서의 정보 흐름: 인젝션, 격리, 세션 분리 | Information Flow in LLM Agents: Injection, Isolation, and Session Separation |
| 6장 | `/ko/ch06-declassification-and-causal-logs/` | `/en/ch06-declassification-and-causal-logs/` | 기밀 해제와 감사 가능한 인과 로그 | Declassification and Auditable Causal Logs |
| 7장 | `/ko/ch07-transport-and-identity/` | `/en/ch07-transport-and-identity/` | 전송과 신원: 암호학적 귀속과 루프 방지 | Transport and Identity: Cryptographic Attribution and Loop Prevention |
| 8장 | `/ko/ch08-case-study-peersync/` | `/en/ch08-case-study-peersync/` | 사례 연구: BotArk PeerSync와 범용 AI 게이트웨이 패턴 | Case Study: BotArk PeerSync and General AI Gateway Patterns |
| 9장 | `/ko/ch09-principles-and-open-problems/` | `/en/ch09-principles-and-open-problems/` | 설계 원칙과 미해결 과제 | Design Principles and Open Problems |
| 참고문헌 | `/ko/references/` | `/en/references/` | 참고문헌 | References |
| 용어 색인 | `/ko/glossary/` | `/en/glossary/` | 용어집 | Glossary |
| 도식 모음 | `/ko/figures/` | `/en/figures/` | 도식 모음 | Figures |

### 3.4 위키 용어·개념 문서 (모두 `/ko/wiki/<slug>/` ↔ `/en/wiki/<slug>/`)

| slug | KO 표제어 | EN entry | 관련 장 | 핵심 문헌 키 |
|---|---|---|---|---|
| `agentic-messaging` | 에이전틱 메시징 | Agentic Messaging | 1, 9 | — (시드 원문 개념) |
| `single-principal-orchestration` | 단일 주체 오케스트레이션 | Single-Principal Orchestration | 1 | `hammond2025` |
| `ai-slop` | AI 슬롭 | AI Slop | 2 | `kommers2026` |
| `model-collapse` | 모델 붕괴 | Model Collapse | 2 | `shumailov2024`, `gerstgrasser2024` |
| `conways-law` | 콘웨이의 법칙 | Conway's Law | 2 | `conway1968` |
| `inbox-model` | 인박스 모델 | Inbox Model | 3 | `whittaker1996`, `dabbish2006` |
| `indirect-prompt-injection` | 간접 프롬프트 인젝션 | Indirect Prompt Injection | 3, 5 | `greshake2023`, `liu2024` |
| `information-flow-control` | 정보 흐름 제어 | Information Flow Control | 4 | `denning1976`, `sabelfeld2003` |
| `bell-lapadula` | 벨-라파둘라 모델 | Bell–LaPadula Model | 4, 5 | `bell1976` |
| `star-property` | ★-속성 (No Write Down) | ★-Property (No Write Down) | 4 | `bell1976` |
| `biba` | 비바 무결성 모델 | Biba Integrity Model | 4, 5 | `biba1977` |
| `lattice-model` | 격자 모델 | Lattice Model | 4 | `denning1976` |
| `confinement-problem` | 봉쇄 문제 | Confinement Problem | 4 | `lampson1973` |
| `difc` | 분산 정보 흐름 제어 | Decentralized Information Flow Control (DIFC) | 4 | `myers1997`, `myers2000` |
| `decentralized-label-model` | 분산 레이블 모델 | Decentralized Label Model | 4 | `myers1997`, `myers2000` |
| `taint-tracking` | 오염 추적 | Taint Tracking | 4, 5, 8 | `sabelfeld2003`, `botark_i195` |
| `asbestos-histar-flume` | Asbestos·HiStar·Flume | Asbestos, HiStar, and Flume | 4 | `efstathopoulos2005`, `zeldovich2006`, `krohn2007` |
| `dual-llm-pattern` | 이중 LLM 패턴 | Dual LLM Pattern | 5 | `willison2023` |
| `camel` | CaMeL | CaMeL | 5 | `debenedetti2025` |
| `fides` | FIDES | FIDES | 5, 6 | `costa2025` |
| `read-write-session-separation` | 읽기·쓰기 세션 분리 | Read/Write Session Separation | 5, 8 | `willison2023`, `beurer2025` |
| `declassification` | 기밀 해제 | Declassification | 6 | `sabelfeld2009` |
| `t2-approval-gate` | T2 승인 게이트 | T2 Approval Gate | 5, 6, 8 | `sabelfeld2009`, `botark_i195` |
| `owner-approval-gate` | 소유자 승인 게이트 | Owner Approval Gate | 6, 8 | `botark_i195` |
| `causal-log` | 감사 가능한 인과 로그 | Auditable Causal Log | 6 | `pasquier2017`, `sequeira2026` |
| `provenance` | 출처 추적 | Provenance | 6 | `pasquier2017`, `sequeira2026` |
| `peer-room-isolation` | 피어 방 격리 | Peer-Room Isolation | 6, 8 | `botark_i195`, `botark_rfc` |
| `noise-xx` | Noise XX 핸드셰이크 | Noise XX Handshake | 7, 8 | `perrin2018`, `botark_pr212`, `botark_pr214` |
| `double-ratchet` | 더블 래칫 | Double Ratchet | 7 | `perrin2025` |
| `mls` | MLS | Messaging Layer Security (MLS) | 7 | `barnes2023` |
| `didcomm` | DIDComm | DIDComm | 7 | `didcomm` |
| `anp` | 에이전트 네트워크 프로토콜 | Agent Network Protocol (ANP) | 7 | `anp`, `ehtesham2025` |
| `mcp` | 모델 컨텍스트 프로토콜 | Model Context Protocol (MCP) | 7 | `mcp` |
| `a2a` | A2A 프로토콜 | Agent2Agent (A2A) Protocol | 7 | `a2a`, `ehtesham2025` |
| `fipa-acl-kqml` | FIPA ACL과 KQML | FIPA ACL and KQML | 3, 7 | `fipa2002`, `finin1994`, `labrou1999` |
| `owner-signed-roster` | 소유자 서명 로스터 | Owner-Signed Roster | 7, 8 | `botark_rfc` |
| `bot-cert` | 봇 인증서 (BotCert) | Bot Certificate (BotCert) | 7, 8 | `botark_rfc` |
| `cryptographic-attribution` | 암호학적 신원 귀속 | Cryptographic Attribution | 7 | `perrin2018`, `botark_pr217` |
| `bot-loop-prevention` | 봇 루프(핑퐁) 방지 | Bot Loop (Ping-Pong) Prevention | 7, 8 | `botark_rfc` |
| `botark-peersync` | BotArk PeerSync | BotArk PeerSync | 8 | `botark_i175`, `botark_pr180`, `botark_i195`, `botark_pr212`, `botark_pr214`, `botark_pr217` |

용어 문서 구성(KO/EN 동일): 한 줄 정의 → 설명(본문보다 짧고 독립적으로 읽힘) → 관련 장 링크 → 관련 용어 링크 → 참고문헌 키 링크(`/references/#ref-<key>`) → "다른 언어로 보기".

### 3.5 참고문헌 페이지와 앵커
- `/ko/references/`와 `/en/references/`는 같은 키·같은 순서를 쓴다. 각 항목 앵커 `#ref-<key>` (예: `#ref-bell1976`).
- 장 본문의 인용 `[n]` → 그 장 하단 참고문헌 `#ref-<key>` → 참고문헌 페이지 `#ref-<key>` → 원문(DOI/arXiv/사양 URL).
- 참고문헌 항목마다 "인용한 곳" 역링크(장·용어 문서)를 둔다.
- 번호 `[n]`은 장마다 처음 인용된 순서로 매기되, 언어판 사이에서 같은 번호가 같은 문헌을 가리키도록 KO/EN을 같은 원고 소스에서 생성한다.

### 3.6 상호 링크 규칙
- 본문에서 용어가 처음 나오면 해당 위키 문서로 링크(같은 언어판 안에서).
- 각 장 끝: 이전/다음 장, 관련 위키 문서, 관련 도식.
- 위키 문서 → 관련 장·용어·참고문헌. 도식 페이지 → 도식이 쓰인 장.
- 언어 전환 링크는 항상 **같은 문서의 반대 언어판**을 가리킨다(홈으로 보내지 않음).

### 3.7 빌드 구조(다음 단계 제안)
```
agent-messaging-book/
  research/            # 1단계 문헌·사례 검증
  outline.md
  manuscript/ko/*.md   # 장·위키 원고
  manuscript/en/*.md
  figures/*.svg
  site/                # 정적 사이트 생성 결과 (ko/, en/) — 배포 폴더명 dist 대신 site 사용
```
- 소스 저장소는 기본 비공개 + GitHub Pages 공개 배포(사용자 기본 원칙). 저장소 공개 여부는 사용자 확인 후.

---

## 4. 집필 시 주의
- 출처·수치 날조 금지. 본문 인용은 이 목록의 검증 키만 사용하고, 새 문헌이 필요하면 같은 방식으로 실측 후 추가.
- BotArk는 "구현됨(#212, #214) / 리뷰 중(#217) / 설계(#180 RFC, #195 합의)"를 구분해 서술. 소유자 서명 로스터·루프 방지는 설계 단계.
- 비공개 저장소의 비밀키·내부 경로·코드 원문은 인용하지 않는다. 게이트웨이 사례는 공개 가능한 패턴 개념만.
- KO/EN은 번역투가 아니라 각각 자연스러운 기술 문체로, 동등한 깊이로 작성.
