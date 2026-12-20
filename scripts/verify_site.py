import re, sys
from pathlib import Path

DOCS = Path("/workspace/agent-messaging-book/docs")
BASE = "/agent-messaging-architecture"

html_files = sorted(DOCS.rglob("*.html"))
broken_links = []
raw_markers = []
raw_math = []
lang_mismatch = []
secret_hits = []

secret_pats = [
    re.compile(r"kakao-gateway", re.I),
    re.compile(r"gho_[A-Za-z0-9]{10,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY"),
    re.compile(r"/home/box/"),
]

href_re = re.compile(r'(?:href|src)="([^"]+)"')
tag_re = re.compile(r"<(?:script|style|svg)[^>]*>.*?</(?:script|style|svg)>", re.S)

for p in html_files:
    txt = p.read_text(encoding="utf-8")
    rel = str(p.relative_to(DOCS))

    # Secret scan
    for sp in secret_pats:
        if sp.search(txt):
            secret_hits.append((rel, sp.pattern))

    # Internal links check
    for m in href_re.finditer(txt):
        url = m.group(1)
        if url.startswith(("http://", "https://", "#", "mailto:")):
            continue
        if url.startswith(BASE + "/"):
            sub = url[len(BASE)+1:].split("#")[0].split("?")[0]
            target = DOCS / sub
            if sub.endswith("/") or sub == "":
                target = DOCS / sub / "index.html"
            if not target.exists():
                broken_links.append((rel, url, str(target)))

    # Visible text checks (excluding script/style/svg)
    vis = re.sub(r"<[^>]+>", " ", tag_re.sub(" ", txt))
    if re.search(r"\[\[[a-z0-9-]+", vis) or re.search(r"\[@[a-zA-Z0-9_]+\]", vis) or "{{diagram:" in vis:
        raw_markers.append(rel)
    if re.search(r"\$[^$\n]{1,60}\$", vis):
        # allow "$VAR1" inside code examples (which is a single $VAR1, not $...$)
        for mm in re.finditer(r"\$[^$\n]{1,60}\$", vis):
            raw_math.append((rel, mm.group(0)))

    # Language switcher parity check (non-root pages)
    if rel.startswith(("en/", "ko/")):
        sub_rel = rel[3:]
        counterpart = DOCS / ("ko/" if rel.startswith("en/") else "en/") / sub_rel
        if not counterpart.exists():
            lang_mismatch.append(rel)

print(f"HTML pages scanned: {len(html_files)}")
print(f"Broken internal links/assets: {len(broken_links)}")
for b in broken_links[:10]: print("  BROKEN:", b)
print(f"Raw [[...]]/[@...]/{{diagram}} markers: {len(raw_markers)}")
print(f"Raw $...$ math expressions: {len(raw_math)}")
for m in raw_math[:10]: print("  MATH:", m)
print(f"EN/KO page parity mismatches: {len(lang_mismatch)}")
print(f"Secret/private-path hits: {len(secret_hits)}")
for s in secret_hits[:10]: print("  SECRET:", s)

if broken_links or raw_markers or raw_math or lang_mismatch or secret_hits:
    sys.exit(1)
print("SITE VERIFICATION: ALL PASSED.")
