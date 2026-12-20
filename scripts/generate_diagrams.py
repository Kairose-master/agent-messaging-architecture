from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path("/workspace/agent-messaging-book/figures")
OUT.mkdir(parents=True, exist_ok=True)

STYLE = """
  <style>
    .bg { fill: var(--svg-bg, #FAF8F4); }
    .panel { fill: var(--svg-panel, #FFFFFF); stroke: var(--svg-border, #D6D0C4); stroke-width: 1.5; }
    .panel-dashed { fill: var(--svg-panel-alt, #F4F1EA); stroke: var(--svg-border-strong, #9B9488); stroke-width: 1.5; stroke-dasharray: 6 4; }
    .box-blue { fill: var(--svg-blue-bg, #EFF6FF); stroke: var(--svg-blue, #1D4ED8); stroke-width: 1.6; }
    .box-amber { fill: var(--svg-amber-bg, #FFFBEB); stroke: var(--svg-amber, #B45309); stroke-width: 1.6; }
    .box-red { fill: var(--svg-red-bg, #FEF2F2); stroke: var(--svg-red, #B91C1C); stroke-width: 1.6; }
    .box-green { fill: var(--svg-green-bg, #ECFDF5); stroke: var(--svg-green, #047857); stroke-width: 1.6; }
    .box-slate { fill: var(--svg-slate-bg, #F1F5F9); stroke: var(--svg-slate, #475569); stroke-width: 1.5; }
    .title { font: 700 16px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-text, #161B26); }
    .subtitle { font: 600 13.5px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-text, #161B26); }
    .label { font: 600 12.5px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-text, #161B26); }
    .small { font: 400 11.5px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-muted, #4B5563); }
    .mono { font: 600 11.5px 'JetBrains Mono', ui-monospace, monospace; fill: var(--svg-text, #161B26); }
    .badge-blue { font: 700 11px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-blue, #1D4ED8); }
    .badge-amber { font: 700 11px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-amber, #B45309); }
    .badge-red { font: 700 11px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-red, #B91C1C); }
    .badge-green { font: 700 11px system-ui, -apple-system, 'Noto Sans KR', sans-serif; fill: var(--svg-green, #047857); }
    .arrow { stroke: var(--svg-stroke, #334155); stroke-width: 1.8; fill: none; }
    .arrow-blue { stroke: var(--svg-blue, #1D4ED8); stroke-width: 1.8; fill: none; }
    .arrow-amber { stroke: var(--svg-amber, #B45309); stroke-width: 1.8; fill: none; }
    .arrow-red { stroke: var(--svg-red, #B91C1C); stroke-width: 2; fill: none; stroke-dasharray: 5 3; }
    .arrow-green { stroke: var(--svg-green, #047857); stroke-width: 2; fill: none; }
  </style>
  <defs>
    <marker id="m-slate" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--svg-stroke, #334155)"/>
    </marker>
    <marker id="m-blue" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--svg-blue, #1D4ED8)"/>
    </marker>
    <marker id="m-amber" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--svg-amber, #B45309)"/>
    </marker>
    <marker id="m-red" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--svg-red, #B91C1C)"/>
    </marker>
    <marker id="m-green" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--svg-green, #047857)"/>
    </marker>
  </defs>
"""

def wrap(w, h, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}" class="arch-svg">
{STYLE}
  <rect class="bg" x="0" y="0" width="{w}" height="{h}" rx="10"/>
{body}
</svg>
'''

def d1(lang):
    t = {
        "ko": {
            "hdr": "D1. 단일 주체 오케스트레이션 vs 다중 주체 에이전틱 메시징",
            "l_title": "단일 주체 오케스트레이션 (Single-Principal)",
            "l_sub": "단일 신뢰 경계 · 동일 소유자 권한 공유",
            "owner": "소유자 P (단일 계정)",
            "orch": "오케스트레이터",
            "s1": "기획", "s2": "코딩", "s3": "리뷰",
            "l_note": "내부 호출 = 신뢰된 프로시저 호출 (기밀 경계 없음)",
            "r_title": "에이전틱 메시징 (Multi-Principal)",
            "r_sub": "소유자별 로컬 신뢰 경계 · 자격 증명 비공유",
            "pa": "소유자 A (로컬)", "pb": "소유자 B (로컬)", "pc": "소유자 C (로컬)",
            "ba": "봇 A", "bb": "봇 B", "bc": "봇 C",
            "room": "공유 피어 방 (E2EE · 서명 귀속 · 격리 세션)",
            "r_note": "경계 횡단 시 IFC · T2 승인 · 암호학적 서명 강제",
        },
        "en": {
            "hdr": "D1. Single-Principal Orchestration vs. Multi-Principal Agentic Messaging",
            "l_title": "Single-Principal Orchestration",
            "l_sub": "One trust boundary · shared owner privileges",
            "owner": "Owner P (Single Account)",
            "orch": "Orchestrator",
            "s1": "Planner", "s2": "Coder", "s3": "Reviewer",
            "l_note": "Intra-principal calls = trusted procedure calls (no IFC boundary)",
            "r_title": "Multi-Principal Agentic Messaging",
            "r_sub": "Distinct local trust boundaries · zero credential sharing",
            "pa": "Owner A (Local)", "pb": "Owner B (Local)", "pc": "Owner C (Local)",
            "ba": "Bot A", "bb": "Bot B", "bc": "Bot C",
            "room": "Shared Peer Room (E2EE · Signed Attribution · Isolated Sessions)",
            "r_note": "Cross-boundary flows enforce IFC · T2 approval · signatures",
        },
    }[lang]
    body = f'''
  <text x="30" y="34" class="title">{escape(t["hdr"])}</text>
  <!-- Left -->
  <rect x="30" y="54" width="380" height="350" rx="8" class="panel-dashed"/>
  <text x="50" y="80" class="subtitle">{escape(t["l_title"])}</text>
  <text x="50" y="99" class="small">{escape(t["l_sub"])}</text>

  <rect x="120" y="122" width="200" height="40" rx="6" class="box-blue"/>
  <text x="220" y="147" text-anchor="middle" class="label">{escape(t["owner"])}</text>

  <line x1="220" y1="162" x2="220" y2="194" class="arrow-blue" marker-end="url(#m-blue)"/>
  <rect x="135" y="196" width="170" height="40" rx="6" class="box-slate"/>
  <text x="220" y="221" text-anchor="middle" class="label">{escape(t["orch"])}</text>

  <line x1="175" y1="236" x2="105" y2="280" class="arrow" marker-end="url(#m-slate)"/>
  <line x1="220" y1="236" x2="220" y2="280" class="arrow" marker-end="url(#m-slate)"/>
  <line x1="265" y1="236" x2="335" y2="280" class="arrow" marker-end="url(#m-slate)"/>

  <rect x="55" y="282" width="96" height="40" rx="6" class="panel"/>
  <text x="103" y="307" text-anchor="middle" class="label">{escape(t["s1"])}</text>
  <rect x="172" y="282" width="96" height="40" rx="6" class="panel"/>
  <text x="220" y="307" text-anchor="middle" class="label">{escape(t["s2"])}</text>
  <rect x="289" y="282" width="96" height="40" rx="6" class="panel"/>
  <text x="337" y="307" text-anchor="middle" class="label">{escape(t["s3"])}</text>

  <text x="220" y="376" text-anchor="middle" class="small">{escape(t["l_note"])}</text>

  <!-- Right -->
  <rect x="430" y="54" width="460" height="350" rx="8" class="panel"/>
  <text x="450" y="80" class="subtitle">{escape(t["r_title"])}</text>
  <text x="450" y="99" class="small">{escape(t["r_sub"])}</text>

  <!-- Three owner islands -->
  <rect x="450" y="118" width="130" height="122" rx="7" class="panel-dashed"/>
  <text x="515" y="139" text-anchor="middle" class="badge-blue">{escape(t["pa"])}</text>
  <rect x="470" y="154" width="90" height="36" rx="5" class="box-blue"/>
  <text x="515" y="177" text-anchor="middle" class="label">{escape(t["ba"])}</text>
  <text x="515" y="216" text-anchor="middle" class="small">Keys · Vault</text>

  <rect x="595" y="118" width="130" height="122" rx="7" class="panel-dashed"/>
  <text x="660" y="139" text-anchor="middle" class="badge-blue">{escape(t["pb"])}</text>
  <rect x="615" y="154" width="90" height="36" rx="5" class="box-blue"/>
  <text x="660" y="177" text-anchor="middle" class="label">{escape(t["bb"])}</text>
  <text x="660" y="216" text-anchor="middle" class="small">Keys · Vault</text>

  <rect x="740" y="118" width="130" height="122" rx="7" class="panel-dashed"/>
  <text x="805" y="139" text-anchor="middle" class="badge-blue">{escape(t["pc"])}</text>
  <rect x="760" y="154" width="90" height="36" rx="5" class="box-blue"/>
  <text x="805" y="177" text-anchor="middle" class="label">{escape(t["bc"])}</text>
  <text x="805" y="216" text-anchor="middle" class="small">Keys · Vault</text>

  <line x1="515" y1="240" x2="515" y2="294" class="arrow-amber" marker-start="url(#m-amber)" marker-end="url(#m-amber)"/>
  <line x1="660" y1="240" x2="660" y2="294" class="arrow-amber" marker-start="url(#m-amber)" marker-end="url(#m-amber)"/>
  <line x1="805" y1="240" x2="805" y2="294" class="arrow-amber" marker-start="url(#m-amber)" marker-end="url(#m-amber)"/>

  <rect x="450" y="296" width="420" height="52" rx="7" class="box-amber"/>
  <text x="660" y="327" text-anchor="middle" class="label">{escape(t["room"])}</text>

  <text x="660" y="378" text-anchor="middle" class="small">{escape(t["r_note"])}</text>
'''
    return wrap(920, 428, t["hdr"], body)

def d2(lang):
    t = {
        "ko": {
            "hdr": "D2. AI Slop 정보 왜곡 연쇄 (요약본 회귀) vs 살아 있는 맥락 검증",
            "top": "요약본 회귀 (Summary Regression) — 생성 비용 C_gen → 0, 검토 비용 m·C_verify 폭증",
            "s0": "원본 S₀ (A 로컬)", "s0b": "코드 · 예외 조건 · 제약",
            "s1": "1차 요약 S₁", "s1b": "경계 조건 탈락",
            "s2": "2차 재해석 S₂", "s2b": "반례 · 가정 소실",
            "s3": "3차 전달 S₃ (C)", "s3b": "그럴듯한 저신호 문서",
            "snr": "신호 대 잡음비(SNR) & 꼬리 제약 보존율 급락",
            "analogy": "* 참고: 모델 붕괴(Shumailov et al. 2024)는 학습 시점 현상이며, 여기서는 '원본 대체 vs 누적'(Gerstgrasser et al. 2024)의 구조적 유비로만 사용",
            "bot": "에이전틱 메시징 대안 — 원본 근거 누적 + 에이전트 간 직접 교차 검증",
            "ba": "A의 로컬 에이전트 (원본 근거 유지)",
            "bb": "B의 로컬 에이전트 (질의·검증)",
            "mid": "출처 해시 + 제약 조건 직접 확인",
        },
        "en": {
            "hdr": "D2. AI Slop Distortion Cascade (Summary Regression) vs. Live Context Verification",
            "top": "Summary Regression — Generation cost C_gen → 0 while review cost m·C_verify explodes",
            "s0": "Source S₀ (A Local)", "s0b": "Code · edge cases · invariants",
            "s1": "Hop 1 Digest S₁", "s1b": "Edge cases pruned",
            "s2": "Hop 2 Digest S₂", "s2b": "Assumptions lost",
            "s3": "Hop 3 Handout S₃ (C)", "s3b": "Fluent low-SNR prose",
            "snr": "Signal-to-noise ratio (SNR) & tail-constraint retention decay",
            "analogy": "* Note: Model collapse (Shumailov et al. 2024) is a training-time phenomenon, used strictly as a structural analogy for replacement vs. accumulation (Gerstgrasser et al. 2024).",
            "bot": "Agentic Messaging Remedy — Primary-Source Accumulation + Direct Cross-Verification",
            "ba": "A's Local Agent (Retains Primary Sources)",
            "bb": "B's Local Agent (Queries & Verifies)",
            "mid": "Source pointers + live invariant checks",
        },
    }[lang]
    body = f'''
  <text x="30" y="34" class="title">{escape(t["hdr"])}</text>
  <rect x="30" y="54" width="860" height="202" rx="8" class="panel"/>
  <text x="50" y="79" class="badge-red">{escape(t["top"])}</text>

  <rect x="50" y="96" width="180" height="74" rx="6" class="box-blue"/>
  <text x="140" y="124" text-anchor="middle" class="label">{escape(t["s0"])}</text>
  <text x="140" y="146" text-anchor="middle" class="small">{escape(t["s0b"])}</text>

  <line x1="230" y1="133" x2="264" y2="133" class="arrow-amber" marker-end="url(#m-amber)"/>

  <rect x="266" y="96" width="180" height="74" rx="6" class="box-amber"/>
  <text x="356" y="124" text-anchor="middle" class="label">{escape(t["s1"])}</text>
  <text x="356" y="146" text-anchor="middle" class="small">{escape(t["s1b"])}</text>

  <line x1="446" y1="133" x2="480" y2="133" class="arrow-amber" marker-end="url(#m-amber)"/>

  <rect x="482" y="96" width="180" height="74" rx="6" class="box-red"/>
  <text x="572" y="124" text-anchor="middle" class="label">{escape(t["s2"])}</text>
  <text x="572" y="146" text-anchor="middle" class="small">{escape(t["s2b"])}</text>

  <line x1="662" y1="133" x2="696" y2="133" class="arrow-red" marker-end="url(#m-red)"/>

  <rect x="698" y="96" width="172" height="74" rx="6" class="box-red"/>
  <text x="784" y="124" text-anchor="middle" class="label">{escape(t["s3"])}</text>
  <text x="784" y="146" text-anchor="middle" class="small">{escape(t["s3b"])}</text>

  <!-- SNR bar -->
  <rect x="50" y="186" width="820" height="10" rx="5" fill="#E5E7EB"/>
  <rect x="50" y="186" width="190" height="10" rx="5" fill="#1D4ED8"/>
  <rect x="240" y="186" width="200" height="10" fill="#D97706"/>
  <rect x="440" y="186" width="430" height="10" rx="5" fill="#DC2626"/>
  <text x="50" y="216" class="small">{escape(t["snr"])}</text>
  <text x="50" y="238" class="small">{escape(t["analogy"])}</text>

  <!-- Bottom remedy -->
  <rect x="30" y="274" width="860" height="130" rx="8" class="box-green"/>
  <text x="50" y="300" class="badge-green">{escape(t["bot"])}</text>

  <rect x="55" y="318" width="275" height="62" rx="6" class="panel"/>
  <text x="192" y="354" text-anchor="middle" class="label">{escape(t["ba"])}</text>

  <line x1="332" y1="349" x2="588" y2="349" class="arrow-green" marker-start="url(#m-green)" marker-end="url(#m-green)"/>
  <rect x="366" y="324" width="188" height="24" rx="4" class="panel"/>
  <text x="460" y="340" text-anchor="middle" class="small">{escape(t["mid"])}</text>

  <rect x="590" y="318" width="275" height="62" rx="6" class="panel"/>
  <text x="727" y="354" text-anchor="middle" class="label">{escape(t["bb"])}</text>
'''
    return wrap(920, 424, t["hdr"], body)

def d3(lang):
    t = {
        "ko": {
            "hdr": "D3. BLP/Biba 격자 + 읽기·쓰기 세션 분리 + T2 기밀 해제 게이트",
            "hi": "HIGH 기밀 · HIGH 무결성 (소유자 로컬 영역)",
            "lo": "LOW 기밀 · LOW 무결성 (외부 피어 방 영역)",
            "mem": "로컬 메모리 · 파일 · MCP 도구",
            "rsess": "로컬 읽기 세션 (High)",
            "rsess2": "외부 전송 도구 없음",
            "gate": "T2 소유자 승인 게이트 (기밀 해제)",
            "gate2": "전문 + 출처 표시 · 해시 고정(WYSIWYS)",
            "wsess": "피어 방 격리 세션 (Low / 무맥락)",
            "wsess2": "로컬 메모리·파일·MCP 접근 차단",
            "room": "외부 공유 피어 방",
            "blp": "★-속성 차단 (No Write Down)",
            "biba": "Biba 차단 (No Write Up / 단방향 Taint)",
            "ok": "승인 후 방출 (Declassify)",
        },
        "en": {
            "hdr": "D3. BLP/Biba Boundaries + Read/Write Session Separation + T2 Declassification Gate",
            "hi": "HIGH Confidentiality · HIGH Integrity (Owner Local Domain)",
            "lo": "LOW Confidentiality · LOW Integrity (External Peer-Room Domain)",
            "mem": "Local Memory · Files · MCP Tools",
            "rsess": "Local Read Session (High)",
            "rsess2": "No external send tools mounted",
            "gate": "T2 Owner Approval Gate (Declassifier)",
            "gate2": "Exact text + sources · hash-pinned",
            "wsess": "Isolated Peer-Room Session (Low / Context-Free)",
            "wsess2": "Zero local memory, files, or MCP tools",
            "room": "External Shared Peer Room",
            "blp": "★-Property Block (No Write Down)",
            "biba": "Biba Block (No Write Up / One-Way Taint)",
            "ok": "Approved Release (Declassify)",
        },
    }[lang]
    body = f'''
  <text x="30" y="34" class="title">{escape(t["hdr"])}</text>

  <!-- High zone -->
  <rect x="30" y="54" width="860" height="145" rx="8" class="box-blue"/>
  <text x="50" y="79" class="badge-blue">{escape(t["hi"])}</text>

  <rect x="55" y="98" width="260" height="76" rx="6" class="panel"/>
  <text x="185" y="141" text-anchor="middle" class="label">{escape(t["mem"])}</text>

  <line x1="315" y1="136" x2="390" y2="136" class="arrow-blue" marker-end="url(#m-blue)"/>

  <rect x="392" y="98" width="250" height="76" rx="6" class="panel"/>
  <text x="517" y="131" text-anchor="middle" class="label">{escape(t["rsess"])}</text>
  <text x="517" y="153" text-anchor="middle" class="small">{escape(t["rsess2"])}</text>

  <!-- Middle Gate -->
  <rect x="615" y="216" width="255" height="68" rx="7" class="box-green"/>
  <text x="742" y="244" text-anchor="middle" class="badge-green">{escape(t["gate"])}</text>
  <text x="742" y="266" text-anchor="middle" class="small">{escape(t["gate2"])}</text>

  <!-- Low zone -->
  <rect x="30" y="302" width="860" height="145" rx="8" class="box-amber"/>
  <text x="50" y="327" class="badge-amber">{escape(t["lo"])}</text>

  <rect x="55" y="346" width="320" height="76" rx="6" class="panel"/>
  <text x="215" y="379" text-anchor="middle" class="label">{escape(t["wsess"])}</text>
  <text x="215" y="401" text-anchor="middle" class="small">{escape(t["wsess2"])}</text>

  <line x1="375" y1="384" x2="555" y2="384" class="arrow-amber" marker-start="url(#m-amber)" marker-end="url(#m-amber)"/>

  <rect x="557" y="346" width="313" height="76" rx="6" class="panel"/>
  <text x="713" y="389" text-anchor="middle" class="label">{escape(t["room"])}</text>

  <!-- Blocked arrows -->
  <!-- Biba block: Low session -> High memory -->
  <line x1="185" y1="346" x2="185" y2="176" class="arrow-red" marker-end="url(#m-red)"/>
  <rect x="44" y="236" width="282" height="28" rx="5" class="box-red"/>
  <text x="185" y="255" text-anchor="middle" class="badge-red">✕  {escape(t["biba"])}</text>

  <!-- BLP block: High read session -> External room directly -->
  <line x1="480" y1="174" x2="480" y2="344" class="arrow-red" marker-end="url(#m-red)"/>
  <rect x="348" y="236" width="248" height="28" rx="5" class="box-red"/>
  <text x="472" y="255" text-anchor="middle" class="badge-red">✕  {escape(t["blp"])}</text>

  <!-- Approved path: High read -> Gate -> Room -->
  <path d="M 642 136 L 742 136 L 742 214" class="arrow-green" marker-end="url(#m-green)"/>
  <line x1="742" y1="284" x2="742" y2="344" class="arrow-green" marker-end="url(#m-green)"/>
  <text x="754" y="321" class="badge-green">{escape(t["ok"])}</text>
'''
    return wrap(920, 468, t["hdr"], body)

def d4(lang):
    t = {
        "ko": {
            "hdr": "D4. 감사 가능한 인과 로그(Provenance DAG) & 피어 방 격리",
            "top": "호스트 메인 프로세스 (신뢰 참조 모니터 · 브랜드 Taint 경계)",
            "n1": "1. INGEST", "n1b": "sender_peer_id · taint",
            "n2": "2. CONTEXT_READ", "n2b": "source_uri · slice_hash",
            "n3": "3. MODEL_GEN", "n3b": "parent_ids[] · output_hash",
            "n4": "4. DECLASSIFY", "n4b": "owner_id · approved_hash",
            "n5": "5. EMIT", "n5b": "frame_sig · wire_hash",
            "iso": "기본값 피어 방 경로: CONTEXT_READ = ∅ (무맥락 격리 세션 → 로컬 기밀 유출 구조적 불가)",
            "replay": "사후 감사 & 반사실적 리플레이 (EMIT에서 parent_ids 역추적 → 실제 컨텍스트·승인 증명)",
        },
        "en": {
            "hdr": "D4. Auditable Causal Log (Provenance DAG) & Peer-Room Isolation",
            "top": "Host Main Process (Trusted Reference Monitor · Branded Taint Boundary)",
            "n1": "1. INGEST", "n1b": "sender_peer_id · taint",
            "n2": "2. CONTEXT_READ", "n2b": "source_uri · slice_hash",
            "n3": "3. MODEL_GEN", "n3b": "parent_ids[] · output_hash",
            "n4": "4. DECLASSIFY", "n4b": "owner_id · approved_hash",
            "n5": "5. EMIT", "n5b": "frame_sig · wire_hash",
            "iso": "Default Peer-Room Path: CONTEXT_READ = ∅ (Context-free isolated session → zero local secret exposure)",
            "replay": "Post-Hoc Audit & Counterfactual Replay (Walk parent_ids backward from EMIT → verify exact inputs & approval)",
        },
    }[lang]
    body = f'''
  <text x="30" y="34" class="title">{escape(t["hdr"])}</text>
  <rect x="30" y="54" width="860" height="250" rx="8" class="panel"/>
  <text x="50" y="80" class="badge-blue">{escape(t["top"])}</text>

  <!-- Two input nodes -->
  <rect x="52" y="102" width="180" height="66" rx="6" class="box-amber"/>
  <text x="142" y="129" text-anchor="middle" class="mono">{escape(t["n1"])}</text>
  <text x="142" y="151" text-anchor="middle" class="small">{escape(t["n1b"])}</text>

  <rect x="52" y="196" width="180" height="66" rx="6" class="box-blue"/>
  <text x="142" y="223" text-anchor="middle" class="mono">{escape(t["n2"])}</text>
  <text x="142" y="245" text-anchor="middle" class="small">{escape(t["n2b"])}</text>

  <!-- Edges to MODEL_GEN -->
  <path d="M 232 135 L 272 135 L 272 175 L 296 175" class="arrow-amber" marker-end="url(#m-amber)"/>
  <path d="M 232 229 L 272 229 L 272 191 L 296 191" class="arrow-blue" marker-end="url(#m-blue)"/>

  <rect x="298" y="150" width="180" height="66" rx="6" class="box-slate"/>
  <text x="388" y="177" text-anchor="middle" class="mono">{escape(t["n3"])}</text>
  <text x="388" y="199" text-anchor="middle" class="small">{escape(t["n3b"])}</text>

  <line x1="478" y1="183" x2="516" y2="183" class="arrow" marker-end="url(#m-slate)"/>

  <rect x="518" y="150" width="180" height="66" rx="6" class="box-green"/>
  <text x="608" y="177" text-anchor="middle" class="mono">{escape(t["n4"])}</text>
  <text x="608" y="199" text-anchor="middle" class="small">{escape(t["n4b"])}</text>

  <line x1="698" y1="183" x2="736" y2="183" class="arrow-green" marker-end="url(#m-green)"/>

  <rect x="738" y="150" width="132" height="66" rx="6" class="box-blue"/>
  <text x="804" y="177" text-anchor="middle" class="mono">{escape(t["n5"])}</text>
  <text x="804" y="199" text-anchor="middle" class="small">{escape(t["n5b"])}</text>

  <!-- Replay arrow underneath -->
  <path d="M 804 218 L 804 282 L 142 282 L 142 266" class="arrow-blue" stroke-dasharray="5 3" marker-end="url(#m-blue)"/>

  <!-- Bottom info strips -->
  <rect x="30" y="320" width="860" height="42" rx="6" class="box-green"/>
  <text x="50" y="346" class="small">{escape(t["iso"])}</text>

  <rect x="30" y="374" width="860" height="42" rx="6" class="box-slate"/>
  <text x="50" y="400" class="small">{escape(t["replay"])}</text>
'''
    return wrap(920, 434, t["hdr"], body)

def d5(lang):
    t = {
        "ko": {
            "hdr": "D5. Noise XX 핸드셰이크 · 소유자 서명 귀속 · 봇 루프 방지 상태머신",
            "l_title": "1) Noise XX 전송 + 소유자 서명 귀속",
            "pa": "피어 A (Initiator)", "pb": "피어 B (Responder)",
            "pin": "split() 전송 키 + 정적 키 고정 · destroy() 제로화 · nonce ≤ 2³²",
            "chain_t": "소유자 서명 체인 [RFC 설계 단계]",
            "c1": "소유자 Ed25519", "c2": "RoomRoster / BotCert", "c3": "서명된 봇 응답",
            "r_title": "2) 봇 루프 방지 상태머신 [RFC 설계 단계]",
            "st1": "메시지 수신 (INGEST)",
            "st2": "소유자 호출인가? (원격 비기동 기본)",
            "st3": "예산 검사: hop · 시간당 응답 · 바이트",
            "st4": "소유자 승인 게이트 (T2) → 전송",
            "halt": "차단 / 종료 (루프 방지)",
            "yes": "예", "no": "아니오 / 초과",
        },
        "en": {
            "hdr": "D5. Noise XX Handshake · Owner-Signed Attribution · Bot Loop Prevention",
            "l_title": "1) Noise XX Transport + Owner-Signed Attribution",
            "pa": "Peer A (Initiator)", "pb": "Peer B (Responder)",
            "pin": "split() ciphers + static pin · destroy() zeroization · nonce ≤ 2³²",
            "chain_t": "Owner Signature Chain [RFC Design Stage]",
            "c1": "Owner Ed25519", "c2": "RoomRoster / BotCert", "c3": "Signed Bot Reply",
            "r_title": "2) Bot Loop Prevention State Machine [RFC Design]",
            "st1": "Inbound Frame (INGEST)",
            "st2": "Owner-summoned? (No remote auto-run)",
            "st3": "Budget check: hop · replies/hr · bytes",
            "st4": "Owner Approval Gate (T2) → Emit",
            "halt": "Halt / Drop (Loop Prevented)",
            "yes": "Yes / OK", "no": "No / Exceeded",
        },
    }[lang]
    body = f'''
  <text x="30" y="34" class="title">{escape(t["hdr"])}</text>

  <!-- Left panel -->
  <rect x="30" y="54" width="445" height="380" rx="8" class="panel"/>
  <text x="48" y="80" class="subtitle">{escape(t["l_title"])}</text>

  <rect x="50" y="98" width="145" height="34" rx="5" class="box-blue"/>
  <text x="122" y="120" text-anchor="middle" class="label">{escape(t["pa"])}</text>
  <rect x="310" y="98" width="145" height="34" rx="5" class="box-blue"/>
  <text x="382" y="120" text-anchor="middle" class="label">{escape(t["pb"])}</text>

  <line x1="122" y1="132" x2="122" y2="245" stroke="#94A3B8" stroke-width="1.4"/>
  <line x1="382" y1="132" x2="382" y2="245" stroke="#94A3B8" stroke-width="1.4"/>

  <line x1="124" y1="160" x2="380" y2="160" class="arrow-blue" marker-end="url(#m-blue)"/>
  <text x="252" y="154" text-anchor="middle" class="mono">→ e</text>

  <line x1="380" y1="196" x2="124" y2="196" class="arrow-blue" marker-end="url(#m-blue)"/>
  <text x="252" y="190" text-anchor="middle" class="mono">← e, ee, s, es</text>

  <line x1="124" y1="232" x2="380" y2="232" class="arrow-blue" marker-end="url(#m-blue)"/>
  <text x="252" y="226" text-anchor="middle" class="mono">→ s, se</text>

  <rect x="50" y="256" width="405" height="34" rx="5" class="box-green"/>
  <text x="252" y="278" text-anchor="middle" class="small">{escape(t["pin"])}</text>

  <!-- Signature chain -->
  <rect x="50" y="308" width="405" height="108" rx="6" class="panel-dashed"/>
  <text x="66" y="330" class="badge-amber">{escape(t["chain_t"])}</text>

  <rect x="64" y="346" width="106" height="48" rx="5" class="box-amber"/>
  <text x="117" y="375" text-anchor="middle" class="small">{escape(t["c1"])}</text>
  <line x1="170" y1="370" x2="192" y2="370" class="arrow-amber" marker-end="url(#m-amber)"/>

  <rect x="194" y="346" width="128" height="48" rx="5" class="box-amber"/>
  <text x="258" y="375" text-anchor="middle" class="small">{escape(t["c2"])}</text>
  <line x1="322" y1="370" x2="342" y2="370" class="arrow-amber" marker-end="url(#m-amber)"/>

  <rect x="344" y="346" width="98" height="48" rx="5" class="box-amber"/>
  <text x="393" y="375" text-anchor="middle" class="small">{escape(t["c3"])}</text>

  <!-- Right panel: Loop prevention -->
  <rect x="495" y="54" width="395" height="380" rx="8" class="panel"/>
  <text x="513" y="80" class="subtitle">{escape(t["r_title"])}</text>

  <rect x="530" y="100" width="235" height="40" rx="6" class="box-slate"/>
  <text x="647" y="125" text-anchor="middle" class="label">{escape(t["st1"])}</text>
  <line x1="647" y1="140" x2="647" y2="168" class="arrow" marker-end="url(#m-slate)"/>

  <rect x="530" y="170" width="235" height="44" rx="6" class="box-amber"/>
  <text x="647" y="197" text-anchor="middle" class="small">{escape(t["st2"])}</text>
  <line x1="647" y1="214" x2="647" y2="246" class="arrow-green" marker-end="url(#m-green)"/>
  <text x="655" y="234" class="badge-green">{escape(t["yes"])}</text>

  <rect x="530" y="248" width="235" height="44" rx="6" class="box-amber"/>
  <text x="647" y="275" text-anchor="middle" class="small">{escape(t["st3"])}</text>
  <line x1="647" y1="292" x2="647" y2="326" class="arrow-green" marker-end="url(#m-green)"/>
  <text x="655" y="313" class="badge-green">{escape(t["yes"])}</text>

  <rect x="530" y="328" width="235" height="44" rx="6" class="box-green"/>
  <text x="647" y="355" text-anchor="middle" class="label">{escape(t["st4"])}</text>

  <!-- Halt path -->
  <path d="M 765 192 L 824 192 L 824 388" class="arrow-red" marker-end="url(#m-red)"/>
  <line x1="765" y1="270" x2="824" y2="270" class="arrow-red"/>
  <text x="824" y="182" text-anchor="middle" class="badge-red">{escape(t["no"])}</text>

  <rect x="530" y="388" width="335" height="34" rx="5" class="box-red"/>
  <text x="697" y="410" text-anchor="middle" class="badge-red">{escape(t["halt"])}</text>
'''
    return wrap(920, 454, t["hdr"], body)

def d6(lang):
    t = {
        "ko": {
            "hdr": "D6. BotArk PeerSync 계층별 현황 (2026-12-20 KST 실측 기준)",
            "st_m": "구현·병합됨", "st_o": "리뷰 중 (열림)", "st_d": "RFC 설계 단계",
            "rows": [
                ("PR 2a-i (#212)", "구현·병합됨", "box-green", "badge-green", "src/main/crypto/noise/ 순수 이동 · Muse Noise XX 벡터 바이트 동일 고정"),
                ("PR 2a-ii (#214)", "구현·병합됨", "box-green", "badge-green", "영속 정적 키 주입 · NoiseXXResponder · destroy() 제로화 · nonce 상한 2³²"),
                ("PR #217", "리뷰 중 (열림)", "box-blue", "badge-blue", "로컬 신원(peerId) · fail-closed safeStorage · 초대 URI · 재생 방지 · 고정 피어 저장소"),
                ("PR 2b (RFC #180)", "RFC 설계 단계", "box-amber", "badge-amber", "직접 LAN/Tailscale WS · Noise 정합(IKpsk2 vs XX) · 영속 idempotency · 인간 전용 DM"),
                ("PR 3a (RFC #180)", "RFC 설계 단계", "box-amber", "badge-amber", "관리자 Ed25519 서명 RoomRoster(epoch/prevHash) · 최대 16명 · 이중 제시 탐지"),
                ("PR 3b (RFC #180/#195)", "RFC 설계 단계", "box-amber", "badge-amber", "BotCert(≤30일) · 무맥락 격리 러너 · 단방향 Taint · 발신 소유자 승인 · 봇 루프 예산"),
            ],
        },
        "en": {
            "hdr": "D6. BotArk PeerSync Layer Status (Verified 2026-12-20 KST)",
            "st_m": "Merged", "st_o": "Open PR", "st_d": "RFC Design Only",
            "rows": [
                ("PR 2a-i (#212)", "Merged", "box-green", "badge-green", "Mechanical move to src/main/crypto/noise/ · byte-identical Muse Noise XX vectors"),
                ("PR 2a-ii (#214)", "Merged", "box-green", "badge-green", "Persistent static-key injection · NoiseXXResponder · destroy() zeroization · 2³² nonce ceiling"),
                ("PR #217", "Open PR", "box-blue", "badge-blue", "Local identity (peerId) · fail-closed safeStorage · invite URI · replay guard · pinned peer store"),
                ("PR 2b (RFC #180)", "RFC Design Only", "box-amber", "badge-amber", "Direct LAN/Tailscale WS · Noise alignment (IKpsk2 vs XX) · persistent idempotency · human DM"),
                ("PR 3a (RFC #180)", "RFC Design Only", "box-amber", "badge-amber", "Admin Ed25519 RoomRoster (epoch/prevHash) · max 16 members · equivocation detection"),
                ("PR 3b (RFC #180/#195)", "RFC Design Only", "box-amber", "badge-amber", "BotCert (≤30d) · context-free runner · structural taint · outbound owner gate · loop budgets"),
            ],
        },
    }[lang]
    rows_svg = []
    y = 66
    for phase, status, bcls, tcls, desc in t["rows"]:
        rows_svg.append(f'''
  <rect x="30" y="{y}" width="860" height="50" rx="6" class="{bcls}"/>
  <text x="48" y="{y+30}" class="mono">{escape(phase)}</text>
  <rect x="220" y="{y+12}" width="132" height="26" rx="13" class="panel"/>
  <text x="286" y="{y+29}" text-anchor="middle" class="{tcls}">{escape(status)}</text>
  <text x="372" y="{y+30}" class="small">{escape(desc)}</text>''')
        y += 60
    body = f'''
  <text x="30" y="38" class="title">{escape(t["hdr"])}</text>
{''.join(rows_svg)}
'''
    return wrap(920, y + 14, t["hdr"], body)

makers = {
    "d1-topology": d1,
    "d2-slop-cascade": d2,
    "d3-blp-biba-sessions": d3,
    "d4-causal-log-peer-room": d4,
    "d5-noise-roster-loop": d5,
    "d6-peersync-layers": d6,
}

for name, fn in makers.items():
    for lang in ("ko", "en"):
        p = OUT / f"{name}.{lang}.svg"
        p.write_text(fn(lang), encoding="utf-8")

print("Generated SVGs:", len(list(OUT.glob("*.svg"))))
for p in sorted(OUT.glob("*.svg")):
    print(" ", p.name, p.stat().st_size, "bytes")
