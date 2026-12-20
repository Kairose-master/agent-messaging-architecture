import html, json, re, shutil
from pathlib import Path

ROOT = Path("/workspace/agent-messaging-book")
CONTENT = ROOT / "content"
FIGURES = ROOT / "figures"
DOCS = ROOT / "docs"
BASE = "/agent-messaging-architecture"
BT = chr(96)
FENCE = BT * 3

bib_data = json.loads((ROOT / "research" / "bibliography.json").read_text(encoding="utf-8"))
BIB = {e["key"]: e for e in bib_data["entries"]}
BIB_ORDER = [e["key"] for e in bib_data["entries"]]

DIAGRAM_FILES = {
    "D1": ("d1-topology", "단일 주체 오케스트레이션 vs 에이전틱 메시징 토폴로지", "Single-Principal Orchestration vs. Agentic Messaging Topology"),
    "D2": ("d2-slop-cascade", "AI Slop 정보 왜곡 연쇄와 살아 있는 맥락 검증", "AI Slop Distortion Cascade vs. Live Context Verification"),
    "D3": ("d3-blp-biba-sessions", "BLP/Biba 격자 · 읽기·쓰기 세션 분리 · T2 기밀 해제 게이트", "BLP/Biba Boundaries, Read/Write Session Separation, and T2 Declassification Gate"),
    "D4": ("d4-causal-log-peer-room", "감사 가능한 인과 로그(Provenance DAG)와 피어 방 격리", "Auditable Causal Log (Provenance DAG) and Peer-Room Isolation"),
    "D5": ("d5-noise-roster-loop", "Noise XX 핸드셰이크 · 소유자 서명 귀속 · 봇 루프 방지 상태머신", "Noise XX Handshake, Owner-Signed Attribution, and Bot Loop Prevention"),
    "D6": ("d6-peersync-layers", "BotArk PeerSync 계층별 구현·리뷰·설계 현황", "BotArk PeerSync Implementation, Review, and Design Layer Status"),
}

AREA_TITLES = {
    "ko": {
        "A": "A. 협업 병목·조직 통신·AI Slop·정보 왜곡",
        "B": "B. 고전 정보 흐름 제어(IFC) 및 OS 보안",
        "C": "C. LLM 에이전트 프롬프트 인젝션·IFC·런타임 격리",
        "D": "D. 감사 가능한 인과 로그·기밀 해제·세션 분리",
        "E": "E. 에이전트 통신 프로토콜·암호학적 신원·전송 계층",
        "F": "F. 실전 구현 사례와 동반 연구 (BotArk PeerSync · Agent IFC Boundaries · Agent Message Lab, 공개 GitHub)",
    },
    "en": {
        "A": "A. Collaboration Bottlenecks, Organizational Communication & AI Slop",
        "B": "B. Classical Information Flow Control (IFC) & OS Security",
        "C": "C. LLM Agent Prompt Injection, IFC & Runtime Isolation",
        "D": "D. Auditable Causal Logs, Declassification & Session Separation",
        "E": "E. Agent Communication Protocols, Cryptographic Identity & Transport",
        "F": "F. Open-Source Case Study and Companion Research (BotArk PeerSync · Agent IFC Boundaries · Agent Message Lab, Public GitHub)",
    },
}

UI = {
    "ko": {
        "site_title": "에이전트 메시징 아키텍처",
        "nav_home": "홈",
        "nav_chapters": "목차",
        "nav_wiki": "위키 (40)",
        "nav_diagrams": "도식 (6)",
        "nav_refs": "참고문헌 (59)",
        "search_ph": "장·위키·개념 검색...",
        "toc_title": "이 페이지 목차",
        "sidebar_book": "본문",
        "sidebar_wiki": "위키 개념",
        "sidebar_appendix": "부속",
        "preface": "머리말",
        "prev": "이전",
        "next": "다음",
        "footnotes": "이 페이지의 참고문헌",
        "view_all_refs": "전체 참고문헌 보기 →",
        "cited_in": "인용된 페이지",
        "verified_via": "검증 방법",
        "wiki_index_title": "위키 개념 색인 (40)",
        "wiki_index_desc": "본문에서 사용하는 40개 핵심 개념·보안 모델·프로토콜을 독립 레퍼런스 카드로 정리했다.",
        "diagrams_title": "아키텍처 도식 모음 (D1–D6)",
        "diagrams_desc": "한국어판 전용 벡터 SVG 6종. 다크/라이트 모드에 자동 대응한다.",
        "refs_title": "참고문헌 (실측 검증 59건)",
        "refs_desc": "모든 항목은 arXiv API, Crossref, OpenAlex, 공식 사양 페이지, 또는 공개 GitHub REST API로 실측 확인한 1차 문헌과 표준이다.",
        "read_ch": "해당 장 읽기 →",
        "home_cta": "머리말부터 읽기",
        "home_ch1": "1장 바로가기",
        "home_wiki": "위키 색인 (40)",
        "home_tagline": "단일 주체 오케스트레이션을 넘어: 다중 주체 에이전트 시대의 정보 흐름 제어, 암호학적 귀속, 그리고 격리 아키텍처",
        "home_lead": "한 사람이 여러 서브에이전트를 지휘하는 단일 주체 오케스트레이션은 기본기가 되었다. 다음 병목은 서로 다른 소유자와 신뢰 경계를 가진 에이전트들이 맥락을 왜곡 없이 동기화하는 에이전틱 메시징이며, 그 바닥을 지탱하는 것은 프롬프트 요령이 아니라 Bell–LaPadula·Biba·DIFC·명시적 기밀 해제·감사 가능한 인과 로그·Noise XX 같은 정통 시스템 보안이다.",
        "home_stats": [("9장 + 머리말", "완결 모노그래프"), ("40개 위키", "개념·프로토콜 카드"), ("6종 SVG", "KO/EN 아키텍처 도식"), ("59건 실측", "1차 문헌·표준 검증")],
        "chapters_heading": "전체 장 구성",
        "theme_label": "테마 전환",
    },
    "en": {
        "site_title": "Agent Messaging Architecture",
        "nav_home": "Home",
        "nav_chapters": "Chapters",
        "nav_wiki": "Wiki (40)",
        "nav_diagrams": "Diagrams (6)",
        "nav_refs": "References (59)",
        "search_ph": "Search chapters & wiki...",
        "toc_title": "On This Page",
        "sidebar_book": "Monograph",
        "sidebar_wiki": "Wiki Concepts",
        "sidebar_appendix": "Appendix",
        "preface": "Preface",
        "prev": "Previous",
        "next": "Next",
        "footnotes": "References Cited on This Page",
        "view_all_refs": "View full bibliography →",
        "cited_in": "Cited in",
        "verified_via": "Verified via",
        "wiki_index_title": "Wiki Concept Index (40)",
        "wiki_index_desc": "Forty standalone reference cards covering the formal security models, agent defenses, protocols, and design primitives used throughout this monograph.",
        "diagrams_title": "Architecture Diagrams (D1–D6)",
        "diagrams_desc": "Six custom vector SVG diagrams rendered natively in English with full light/dark theme support.",
        "refs_title": "References (59 Verified Primary Sources)",
        "refs_desc": "Every entry was directly verified via the arXiv API, Crossref, OpenAlex, official specification pages, or the public GitHub REST API.",
        "read_ch": "Read chapter →",
        "home_cta": "Start with Preface",
        "home_ch1": "Jump to Chapter 1",
        "home_wiki": "Browse Wiki (40)",
        "home_tagline": "Beyond Single-Principal Orchestration: Information Flow Control, Cryptographic Attribution, and Isolation for Multi-Principal Agents",
        "home_lead": "Single-principal orchestration—one user directing sub-agents inside one trust boundary—is now table stakes. The next bottleneck is agentic messaging across distinct human and organizational trust boundaries, grounded not in prompt admonitions but in Bell–LaPadula, Biba, DIFC, explicit declassification, auditable causal logs, and Noise XX.",
        "home_stats": [("9 Chapters + Preface", "Complete Monograph"), ("40 Wiki Cards", "Cross-Linked Concepts"), ("6 Custom SVGs", "Bilingual Diagrams"), ("59 Verified Refs", "Primary Papers & Specs")],
        "chapters_heading": "Table of Contents",
        "theme_label": "Toggle theme",
    },
}

def parse_frontmatter(text):
    if text.startswith("---\n"):
        parts = text.split("---\n", 2)
        if len(parts) == 3:
            meta = {}
            for line in parts[1].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    k = k.strip(); v = v.strip()
                    if v.startswith("[") or v.startswith('"'):
                        try: meta[k] = json.loads(v)
                        except Exception: meta[k] = v.strip('"')
                    elif v.isdigit(): meta[k] = int(v)
                    else: meta[k] = v
            return meta, parts[2].strip()
    return {}, text.strip()

def render_math(expr, display=False):
    s = expr.strip()
    s = re.sub(r"\\text\{([^}]*)\}", lambda m: f'<span class="m-txt">{html.escape(m.group(1))}</span>', s)
    s = re.sub(r"\\mathcal\{L\}", "𝓛", s)
    repls = [
        (r"\\not\\sqsubseteq", "⋢"), (r"\\sqsubseteq", "⊑"), (r"\\subseteq", "⊆"),
        (r"\\sqcup", "⊔"), (r"\\sqcap", "⊓"), (r"\\implies", "⇒"),
        (r"\\forall", "∀"), (r"\\land", "∧"), (r"\\neq", "≠"),
        (r"\\leq", "≤"), (r"\\le\b", "≤"), (r"\\gg", "≫"),
        (r"\\to\b", "→"), (r"\\in\b", "∈"), (r"\\cdot", "·"),
        (r"\\dots", "…"), (r"\\bot", "⊥"), (r"\\langle", "⟨"),
        (r"\\rangle", "⟩"), (r"\\log", "log"), (r"\\quad", "&emsp;"), (r"\\;", "&ensp;"),
    ]
    for pat, rep in repls:
        s = re.sub(pat, rep, s)
    s = re.sub(r"_\{([^}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"_([A-Za-z0-9])", r"<sub>\1</sub>", s)
    s = re.sub(r"\^\{([^}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\^([A-Za-z0-9])", r"<sup>\1</sup>", s)
    cls = "math-block" if display else "math-inline"
    tag = "div" if display else "span"
    return f'<{tag} class="{cls}">{s}</{tag}>'

def slugify_heading(text, used):
    clean = re.sub(r"<[^>]+>", "", text)
    base = re.sub(r"[^a-zA-Z0-9가-힣\s-]", "", clean).strip().lower()
    base = re.sub(r"\s+", "-", base) or "section"
    cand = base; n = 2
    while cand in used:
        cand = f"{base}-{n}"; n += 1
    used.add(cand)
    return cand

META = {"ko": {}, "en": {}}
CHAPTERS = {"ko": [], "en": []}
WIKIS = {"ko": [], "en": []}

for lang in ("ko", "en"):
    m, body = parse_frontmatter((CONTENT / lang / "preface.md").read_text(encoding="utf-8"))
    META[lang]["preface"] = {"title": m["title"], "url": f"{BASE}/{lang}/preface/", "type": "preface", "body": body, "meta": m}
    for p in sorted((CONTENT / lang / "chapters").glob("*.md")):
        m, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        slug = p.stem
        rec = {"slug": slug, "title": m["title"], "order": m.get("order", 99), "url": f"{BASE}/{lang}/chapters/{slug}/", "type": "chapter", "body": body, "meta": m}
        META[lang][slug] = rec; CHAPTERS[lang].append(rec)
    CHAPTERS[lang].sort(key=lambda x: x["order"])
    for p in sorted((CONTENT / lang / "wiki").glob("*.md")):
        m, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        slug = p.stem
        rec = {"slug": slug, "title": m["title"], "category": m.get("category", "General"), "chapters": m.get("chapters", []), "url": f"{BASE}/{lang}/wiki/{slug}/", "type": "wiki", "body": body, "meta": m}
        META[lang][slug] = rec; WIKIS[lang].append(rec)

BACKLINKS = {"ko": {k: [] for k in BIB_ORDER}, "en": {k: [] for k in BIB_ORDER}}

def render_inline(text, lang, cite_map, cite_order):
    codes = []
    def stash_code(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(codes)-1}\x00"
    s = re.sub(BT + r"([^" + BT + r"]+)" + BT, stash_code, text)
    maths = []
    def stash_math(m):
        maths.append(render_math(m.group(1), display=False))
        return f"\x00MATH{len(maths)-1}\x00"
    s = re.sub(r"(?<!\$)\$(?!\$)([^\$\n]+?)\$(?!\$)", stash_math, s)
    s = html.escape(s)
    def repl_wiki(m):
        slug = m.group(1)
        label = m.group(2) if m.group(2) else META[lang][slug]["title"]
        url = META[lang][slug]["url"]
        cls = "wiki-link" if META[lang][slug]["type"] == "wiki" else "chapter-link"
        return f'<a class="{cls}" href="{url}">{label}</a>'
    s = re.sub(r"\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]", repl_wiki, s)
    def repl_cite(m):
        key = m.group(1)
        if key not in cite_map:
            cite_order.append(key); cite_map[key] = len(cite_order)
        num = cite_map[key]
        return f'<sup class="cite"><a href="#fn-{key}" title="{html.escape(BIB[key]["title"])}">[{num}]</a></sup>'
    s = re.sub(r"\[@([a-zA-Z0-9_]+)\]", repl_cite, s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    for i, mhtml in enumerate(maths): s = s.replace(f"\x00MATH{i}\x00", mhtml)
    for i, chtml in enumerate(codes): s = s.replace(f"\x00CODE{i}\x00", chtml)
    return s

def split_table_row(line):
    prot = re.sub(r"\[\[([^\]]+)\]\]", lambda m: "[[" + m.group(1).replace("|", "\x00PIPE\x00") + "]]", line.strip().strip("|"))
    return [c.replace("\x00PIPE\x00", "|").strip() for c in prot.split("|")]

def render_markdown(md_text, lang):
    lines = md_text.splitlines()
    out = []; toc = []; used_ids = set(); cite_map = {}; cite_order = []
    i = 0; n = len(lines)
    while i < n:
        stripped = lines[i].strip()
        if not stripped: i += 1; continue
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                out.append(render_math(stripped[2:-2], display=True)); i += 1; continue
            buf = [stripped[2:]]; i += 1
            while i < n and not lines[i].strip().endswith("$$"):
                buf.append(lines[i]); i += 1
            if i < n: buf.append(lines[i].strip()[:-2]); i += 1
            out.append(render_math("\n".join(buf), display=True)); continue
        dm = re.match(r"^\{\{diagram:(D[1-6])\}\}$", stripped)
        if dm:
            did = dm.group(1)
            fname, cap_ko, cap_en = DIAGRAM_FILES[did]
            svg = (FIGURES / f"{fname}.{lang}.svg").read_text(encoding="utf-8")
            cap = cap_ko if lang == "ko" else cap_en
            out.append(f'<figure class="diagram-figure" id="diagram-{did.lower()}">{svg}<figcaption>{html.escape(did + ". " + cap)}</figcaption></figure>')
            i += 1; continue
        if stripped.startswith(FENCE):
            lang_code = stripped[3:].strip(); buf = []; i += 1
            while i < n and not lines[i].strip().startswith(FENCE):
                buf.append(lines[i]); i += 1
            i += 1
            cls = f' class="language-{html.escape(lang_code)}"' if lang_code else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(buf))}</code></pre>"); continue
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            rendered_h = render_inline(hm.group(2).strip(), lang, cite_map, cite_order)
            hid = slugify_heading(rendered_h, used_ids)
            if lvl in (2, 3): toc.append((lvl, hid, re.sub(r"<[^>]+>", "", rendered_h)))
            out.append(f'<h{lvl} id="{hid}">{rendered_h}</h{lvl}>'); i += 1; continue
        if stripped.startswith(">"):
            bq = []
            while i < n and lines[i].strip().startswith(">"):
                bq.append(lines[i].strip()[1:].strip()); i += 1
            out.append(f'<blockquote><p>{render_inline(" ".join(bq), lang, cite_map, cite_order)}</p></blockquote>'); continue
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", lines[i+1].strip()):
            hdr_cells = split_table_row(stripped)
            i += 2; rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_table_row(lines[i])); i += 1
            th = "".join(f"<th>{render_inline(c, lang, cite_map, cite_order)}</th>" for c in hdr_cells)
            tb = "".join("<tr>" + "".join(f"<td>{render_inline(c, lang, cite_map, cite_order)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'); continue
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip())); i += 1
            out.append("<ul>" + "".join(f"<li>{render_inline(it, lang, cite_map, cite_order)}</li>" for it in items) + "</ul>"); continue
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip())); i += 1
            out.append("<ol>" + "".join(f"<li>{render_inline(it, lang, cite_map, cite_order)}</li>" for it in items) + "</ol>"); continue
        pbuf = [stripped]; i += 1
        while i < n:
            nxt = lines[i].strip()
            if not nxt or nxt.startswith(("#", ">", FENCE, "$$", "|", "{{diagram:")) or re.match(r"^([-*]|\d+\.)\s+", nxt): break
            pbuf.append(nxt); i += 1
        out.append(f'<p>{render_inline(" ".join(pbuf), lang, cite_map, cite_order)}</p>')
    return "\n".join(out), toc, cite_order

def build_sidebar(lang, current_rel):
    u = UI[lang]
    ch_links = []
    pref_active = ' class="active"' if current_rel == "preface/" else ""
    ch_links.append(f'<li><a href="{BASE}/{lang}/preface/"{pref_active}>{html.escape(u["preface"])}</a></li>')
    for ch in CHAPTERS[lang]:
        act = ' class="active"' if current_rel == f"chapters/{ch['slug']}/" else ""
        ch_links.append(f'<li><a href="{ch["url"]}"{act}>{html.escape(ch["title"])}</a></li>')
    cats = {}
    for w in WIKIS[lang]: cats.setdefault(w["category"], []).append(w)
    wiki_blocks = []
    for cat, items in cats.items():
        open_attr = " open" if any(current_rel == f"wiki/{w['slug']}/" for w in items) else ""
        lis = "".join(f'<li><a href="{w["url"]}"{' class="active"' if current_rel == f"wiki/{w['slug']}/" else ""}>{html.escape(w["title"])}</a></li>' for w in items)
        wiki_blocks.append(f'<details class="wiki-cat"{open_attr}><summary>{html.escape(cat)} ({len(items)})</summary><ul>{lis}</ul></details>')
    diag_act = ' class="active"' if current_rel == "diagrams/" else ""
    ref_act = ' class="active"' if current_rel == "references/" else ""
    wiki_idx_act = ' class="active"' if current_rel == "wiki/" else ""
    return f"""<aside class="sidebar" id="sidebar" aria-label="Navigation">
  <div class="sidebar-section"><div class="sidebar-heading">{html.escape(u["sidebar_book"])}</div><ul class="sidebar-list">{''.join(ch_links)}</ul></div>
  <div class="sidebar-section"><div class="sidebar-heading"><a href="{BASE}/{lang}/wiki/"{wiki_idx_act}>{html.escape(u["sidebar_wiki"])} (40)</a></div>{''.join(wiki_blocks)}</div>
  <div class="sidebar-section"><div class="sidebar-heading">{html.escape(u["sidebar_appendix"])}</div><ul class="sidebar-list"><li><a href="{BASE}/{lang}/diagrams/"{diag_act}>{html.escape(u["nav_diagrams"])}</a></li><li><a href="{BASE}/{lang}/references/"{ref_act}>{html.escape(u["nav_refs"])}</a></li></ul></div>
</aside>"""

def page_shell(lang, rel_path, page_title, main_html, toc=None, nav_prev=None, nav_next=None, cite_order=None, is_home=False):
    u = UI[lang]
    en_url = f"{BASE}/en/{rel_path}"
    ko_url = f"{BASE}/ko/{rel_path}"
    full_title = page_title if is_home else f"{page_title} — {u['site_title']}"
    en_cls = "lang-btn active" if lang == "en" else "lang-btn"
    ko_cls = "lang-btn active" if lang == "ko" else "lang-btn"
    footnotes_html = ""
    if cite_order:
        items = []
        for idx, key in enumerate(cite_order, 1):
            e = BIB[key]
            au = ", ".join(e["authors"][:4]) + (" et al." if len(e["authors"]) > 4 else "")
            yr = f" ({e['year']})" if e.get("year") else ""
            items.append(f'<li id="fn-{key}"><span class="fn-num">[{idx}]</span> <strong>{html.escape(e["title"])}</strong> — {html.escape(au)}{yr}. <em>{html.escape(e["venue"])}</em>. <a href="{BASE}/{lang}/references/#ref-{key}">[ref]</a> <a href="{html.escape(e["url"])}" target="_blank" rel="noopener">↗</a></li>')
        footnotes_html = f'<section class="page-footnotes" aria-label="{html.escape(u["footnotes"])}"><h2>{html.escape(u["footnotes"])}</h2><ol>{"".join(items)}</ol><p class="fn-all"><a href="{BASE}/{lang}/references/">{html.escape(u["view_all_refs"])}</a></p></section>'
    pager_html = ""
    if nav_prev or nav_next:
        p_html = f'<a class="pager-link prev" href="{nav_prev[1]}"><span class="pager-dir">← {html.escape(u["prev"])}</span><span class="pager-title">{html.escape(nav_prev[0])}</span></a>' if nav_prev else "<span></span>"
        n_html = f'<a class="pager-link next" href="{nav_next[1]}"><span class="pager-dir">{html.escape(u["next"])} →</span><span class="pager-title">{html.escape(nav_next[0])}</span></a>' if nav_next else "<span></span>"
        pager_html = f'<nav class="pager" aria-label="Chapter navigation">{p_html}{n_html}</nav>'
    toc_html = ""
    if toc:
        t_items = "".join(f'<li class="toc-l{lvl}"><a href="#{hid}">{html.escape(txt)}</a></li>' for lvl, hid, txt in toc)
        toc_html = f'<aside class="toc-rail" aria-label="{html.escape(u["toc_title"])}"><div class="toc-title">{html.escape(u["toc_title"])}</div><ul>{t_items}</ul></aside>'
    sidebar_html = build_sidebar(lang, rel_path)
    return f"""<!DOCTYPE html>
<html lang="{lang}" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(full_title)}</title>
  <link rel="alternate" hreflang="en" href="https://kairose-master.github.io{en_url}">
  <link rel="alternate" hreflang="ko" href="https://kairose-master.github.io{ko_url}">
  <link rel="alternate" hreflang="x-default" href="https://kairose-master.github.io{en_url}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,700;1,6..72,400&family=Noto+Sans+KR:wght@400;500;600;700&family=Noto+Serif+KR:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{BASE}/assets/style.css">
  <script>(function(){{var t=localStorage.getItem("ama.theme");if(t==="dark"||(!t&&window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches))document.documentElement.setAttribute("data-theme","dark");}})();</script>
</head>
<body data-lang="{lang}" data-base="{BASE}">
  <header class="topbar"><div class="topbar-inner">
    <div class="topbar-left">
      <button class="menu-btn" id="menuBtn" aria-label="Menu" aria-expanded="false">☰</button>
      <a class="brand" href="{BASE}/{lang}/"><span class="brand-title">{html.escape(u["site_title"])}</span></a>
      <nav class="topnav" aria-label="Primary">
        <a href="{BASE}/{lang}/"{' class="active"' if rel_path == "" else ""}>{html.escape(u["nav_home"])}</a>
        <a href="{BASE}/{lang}/chapters/ch01-after-orchestration/"{' class="active"' if rel_path.startswith("chapters/") else ""}>{html.escape(u["nav_chapters"])}</a>
        <a href="{BASE}/{lang}/wiki/"{' class="active"' if rel_path.startswith("wiki/") else ""}>{html.escape(u["nav_wiki"])}</a>
        <a href="{BASE}/{lang}/diagrams/"{' class="active"' if rel_path == "diagrams/" else ""}>{html.escape(u["nav_diagrams"])}</a>
        <a href="{BASE}/{lang}/references/"{' class="active"' if rel_path == "references/" else ""}>{html.escape(u["nav_refs"])}</a>
      </nav>
    </div>
    <div class="topbar-right">
      <div class="search-wrap"><input type="search" id="searchInput" class="search-input" placeholder="{html.escape(u["search_ph"])}" autocomplete="off" aria-label="Search"><div class="search-results" id="searchResults" hidden></div></div>
      <button class="theme-btn" id="themeBtn" aria-label="{html.escape(u["theme_label"])}" title="{html.escape(u["theme_label"])}">◐</button>
      <div class="lang-switch" role="group" aria-label="Language"><a class="{en_cls}" href="{en_url}" lang="en">EN</a><span class="lang-sep">|</span><a class="{ko_cls}" href="{ko_url}" lang="ko">한국어</a></div>
    </div>
  </div></header>
  <div class="drawer-backdrop" id="drawerBackdrop" hidden></div>
  <div class="layout">
    {sidebar_html}
    <main class="content" id="mainContent">
      <article class="prose">{main_html}{footnotes_html}</article>
      {pager_html}
      <footer class="site-footer"><span>Agent Messaging Architecture · 『에이전트 메시징 아키텍처』</span><span>59 Verified Primary Sources · Bilingual Wiki Edition</span></footer>
    </main>
    {toc_html}
  </div>
  <script src="{BASE}/assets/app.js" defer></script>
</body></html>"""

if DOCS.exists(): shutil.rmtree(DOCS)
(DOCS / "assets" / "figures").mkdir(parents=True, exist_ok=True)
(DOCS / ".nojekyll").write_text("", encoding="utf-8")
for p in FIGURES.glob("*.svg"): shutil.copy2(p, DOCS / "assets" / "figures" / p.name)
for a in (ROOT / "scripts" / "assets").glob("*"): shutil.copy2(a, DOCS / "assets" / a.name)

root_index = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Agent Messaging Architecture</title><meta http-equiv="refresh" content="0; url={BASE}/en/"><link rel="canonical" href="https://kairose-master.github.io{BASE}/en/"><script>window.location.replace("{BASE}/en/");</script><style>body{{font-family:system-ui,sans-serif;background:#FAF8F4;color:#161B26;display:flex;min-height:100vh;align-items:center;justify-content:center;margin:0}}.card{{padding:2rem 2.5rem;border:1px solid #E2DDD3;background:#fff;border-radius:8px;text-align:center}}a{{color:#1D4ED8;text-decoration:none;font-weight:600;margin:0 .75rem}}</style></head><body><div class="card"><h1>Agent Messaging Architecture</h1><p>Redirecting to English edition…</p><p><a href="{BASE}/en/">English Edition (/en/)</a> · <a href="{BASE}/ko/">한국어판 (/ko/)</a></p></div></body></html>"""
(DOCS / "index.html").write_text(root_index, encoding="utf-8")

for lang in ("ko", "en"):
    u = UI[lang]; search_items = []
    pref = META[lang]["preface"]
    p_html, p_toc, p_cites = render_markdown(pref["body"], lang)
    for k in p_cites: BACKLINKS[lang][k].append((pref["title"], pref["url"]))
    out_p = DOCS / lang / "preface" / "index.html"; out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(page_shell(lang, "preface/", pref["title"], p_html, p_toc, None, (CHAPTERS[lang][0]["title"], CHAPTERS[lang][0]["url"]), p_cites), encoding="utf-8")
    search_items.append({"title": pref["title"], "url": pref["url"], "kind": u["preface"], "snippet": re.sub(r"<[^>]+>", "", p_html)[:180]})

    ch_list = CHAPTERS[lang]
    for idx, ch in enumerate(ch_list):
        c_html, c_toc, c_cites = render_markdown(ch["body"], lang)
        for k in c_cites: BACKLINKS[lang][k].append((ch["title"], ch["url"]))
        prev_nav = (pref["title"], pref["url"]) if idx == 0 else (ch_list[idx-1]["title"], ch_list[idx-1]["url"])
        next_nav = (ch_list[idx+1]["title"], ch_list[idx+1]["url"]) if idx + 1 < len(ch_list) else (u["nav_refs"], f"{BASE}/{lang}/references/")
        rel = f"chapters/{ch['slug']}/"
        out_c = DOCS / lang / "chapters" / ch["slug"] / "index.html"; out_c.parent.mkdir(parents=True, exist_ok=True)
        out_c.write_text(page_shell(lang, rel, ch["title"], c_html, c_toc, prev_nav, next_nav, c_cites), encoding="utf-8")
        search_items.append({"title": ch["title"], "url": ch["url"], "kind": u["nav_chapters"], "snippet": re.sub(r"<[^>]+>", "", c_html)[:180]})

    for w in WIKIS[lang]:
        w_html, w_toc, w_cites = render_markdown(w["body"], lang)
        for k in w_cites: BACKLINKS[lang][k].append((w["title"], w["url"]))
        rel = f"wiki/{w['slug']}/"
        badge = f'<div class="wiki-meta"><span class="pill">{html.escape(w["category"])}</span></div>'
        out_w = DOCS / lang / "wiki" / w["slug"] / "index.html"; out_w.parent.mkdir(parents=True, exist_ok=True)
        out_w.write_text(page_shell(lang, rel, w["title"], badge + w_html, w_toc, None, None, w_cites), encoding="utf-8")
        search_items.append({"title": w["title"], "url": w["url"], "kind": f"Wiki · {w['category']}", "snippet": re.sub(r"<[^>]+>", "", w_html)[:180]})

    cats = {}
    for w in WIKIS[lang]: cats.setdefault(w["category"], []).append(w)
    wi_parts = [f'<h1>{html.escape(u["wiki_index_title"])}</h1>', f'<p class="lead">{html.escape(u["wiki_index_desc"])}</p>']
    wi_toc = []
    for cat, items in cats.items():
        cid = re.sub(r"[^a-z0-9]+", "-", cat.lower()).strip("-")
        wi_toc.append((2, cid, cat))
        cards = "".join(f'<a class="wiki-card" href="{w["url"]}"><strong>{html.escape(w["title"])}</strong><span>{html.escape(w["slug"])}</span></a>' for w in items)
        wi_parts.append(f'<h2 id="{cid}">{html.escape(cat)} ({len(items)})</h2><div class="wiki-grid">{cards}</div>')
    out_wi = DOCS / lang / "wiki" / "index.html"; out_wi.parent.mkdir(parents=True, exist_ok=True)
    out_wi.write_text(page_shell(lang, "wiki/", u["wiki_index_title"], "\n".join(wi_parts), wi_toc), encoding="utf-8")

    diag_ch_map = {"D1":"ch01-after-orchestration","D2":"ch02-bottlenecks-and-slop","D3":"ch05-ifc-for-llm-agents","D4":"ch06-declassification-and-causal-logs","D5":"ch07-transport-and-identity","D6":"ch08-case-study-peersync"}
    d_parts = [f'<h1>{html.escape(u["diagrams_title"])}</h1>', f'<p class="lead">{html.escape(u["diagrams_desc"])}</p>']
    d_toc = []
    for did, (fname, cko, cen) in DIAGRAM_FILES.items():
        cap = cko if lang == "ko" else cen
        svg = (FIGURES / f"{fname}.{lang}.svg").read_text(encoding="utf-8")
        ch_rec = META[lang][diag_ch_map[did]]
        d_toc.append((2, did.lower(), f"{did}. {cap}"))
        d_parts.append(f'<h2 id="{did.lower()}">{html.escape(did + ". " + cap)}</h2><p class="diag-link"><a href="{ch_rec["url"]}#diagram-{did.lower()}">{html.escape(u["read_ch"])} {html.escape(ch_rec["title"])}</a></p><figure class="diagram-figure">{svg}</figure>')
    out_d = DOCS / lang / "diagrams" / "index.html"; out_d.parent.mkdir(parents=True, exist_ok=True)
    out_d.write_text(page_shell(lang, "diagrams/", u["diagrams_title"], "\n".join(d_parts), d_toc), encoding="utf-8")

    r_parts = [f'<h1>{html.escape(u["refs_title"])}</h1>', f'<p class="lead">{html.escape(u["refs_desc"])}</p>']
    r_toc = []
    for area in "ABCDEF":
        atitle = AREA_TITLES[lang][area]; aid = f"area-{area.lower()}"
        entries = [BIB[k] for k in BIB_ORDER if BIB[k]["area"] == area]
        r_toc.append((2, aid, f"{area} ({len(entries)})"))
        lis = []
        for e in entries:
            key = e["key"]; au = ", ".join(e["authors"]); yr = f" ({e['year']})" if e.get("year") else ""
            ids_str = " · ".join(f"{ik}: {iv}" for ik, iv in e.get("ids", {}).items())
            seen = set(); bl_links = []
            for bt, bu in BACKLINKS[lang][key]:
                if bu not in seen: seen.add(bu); bl_links.append(f'<a href="{bu}">{html.escape(bt)}</a>')
            bl_html = f'<div class="ref-backlinks"><strong>{html.escape(u["cited_in"])}:</strong> ' + ", ".join(bl_links) + "</div>" if bl_links else ""
            ver_html = f'<div class="ref-ver">{html.escape(u["verified_via"])}: {html.escape("; ".join(e["verified_via"]))}</div>'
            lis.append(f'<li class="ref-item" id="ref-{key}"><div class="ref-key"><code>@{key}</code></div><div class="ref-body"><strong>{html.escape(e["title"])}</strong><br><span class="ref-authors">{html.escape(au)}{yr}</span> · <em>{html.escape(e["venue"])}</em><br><a class="ref-url" href="{html.escape(e["url"])}" target="_blank" rel="noopener">{html.escape(e["url"])}</a>{(" · <span class=\"ref-ids\">" + html.escape(ids_str) + "</span>") if ids_str else ""}{ver_html}{bl_html}</div></li>')
        r_parts.append(f'<h2 id="{aid}">{html.escape(atitle)}</h2><ul class="ref-list">{"".join(lis)}</ul>')
    out_r = DOCS / lang / "references" / "index.html"; out_r.parent.mkdir(parents=True, exist_ok=True)
    out_r.write_text(page_shell(lang, "references/", u["refs_title"], "\n".join(r_parts), r_toc), encoding="utf-8")

    stats_html = "".join(f'<div class="stat-box"><div class="stat-num">{html.escape(n)}</div><div class="stat-lbl">{html.escape(l)}</div></div>' for n, l in u["home_stats"])
    ch_cards = []
    for ch in ch_list:
        first_p = ""
        for ln in ch["body"].splitlines():
            st = ln.strip()
            if st and not st.startswith(("#", ">", "|", "-", "*", FENCE, "$$")):
                first_p = re.sub(r"\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), st)
                first_p = re.sub(r"\[@[a-zA-Z0-9_]+\]", "", first_p)
                first_p = re.sub(r"\*\*([^*]+)\*\*", r"\1", first_p); first_p = re.sub(r"\$([^$]+)\$", r"\1", first_p); break
        ch_cards.append(f'<a class="chapter-card" href="{ch["url"]}"><div class="ch-card-num">0{ch["order"]}</div><div class="ch-card-body"><h3>{html.escape(ch["title"])}</h3><p>{html.escape(first_p[:165])}…</p></div></a>')
    home_html = f"""<section class="hero"><div class="hero-kicker">MONOGRAPH · WIKI EDITION · KO / EN</div><h1>{html.escape(u["site_title"])}</h1><p class="hero-sub">{html.escape(u["home_tagline"])}</p><p class="hero-lead">{html.escape(u["home_lead"])}</p><div class="hero-actions"><a class="btn-primary" href="{BASE}/{lang}/preface/">{html.escape(u["home_cta"])}</a><a class="btn-secondary" href="{BASE}/{lang}/chapters/ch01-after-orchestration/">{html.escape(u["home_ch1"])}</a><a class="btn-secondary" href="{BASE}/{lang}/wiki/">{html.escape(u["home_wiki"])}</a></div><div class="stats-grid">{stats_html}</div></section><section class="toc-home"><h2>{html.escape(u["chapters_heading"])}</h2><div class="chapter-grid">{"".join(ch_cards)}</div></section>"""
    out_h = DOCS / lang / "index.html"; out_h.parent.mkdir(parents=True, exist_ok=True)
    out_h.write_text(page_shell(lang, "", u["site_title"], home_html, None, None, None, None, is_home=True), encoding="utf-8")
    (DOCS / "assets" / f"search-{lang}.json").write_text(json.dumps(search_items, ensure_ascii=False), encoding="utf-8")

print(f"Built {len(list(DOCS.rglob('*.html')))} HTML pages into {DOCS}")