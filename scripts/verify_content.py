import json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
bib = json.loads((ROOT / "research" / "bibliography.json").read_text(encoding="utf-8"))
valid_bib_keys = {e["key"] for e in bib["entries"]}

def list_rel(lang):
    base = CONTENT / lang
    return sorted(str(p.relative_to(base)) for p in base.rglob("*.md"))

ko_files = list_rel("ko")
en_files = list_rel("en")

assert ko_files == en_files, f"KO/EN mismatch: only_ko={set(ko_files)-set(en_files)}, only_en={set(en_files)-set(ko_files)}"
assert len(ko_files) >= 50, f"Expected at least 50 files per lang, got {len(ko_files)}"

ko_chapters = [f for f in ko_files if f.startswith("chapters/")]
ko_wiki = [f for f in ko_files if f.startswith("wiki/")]
assert len(ko_chapters) == 9, f"Expected 9 chapters, got {len(ko_chapters)}"
assert len(ko_wiki) >= 40, f"Expected at least 40 wiki entries, got {len(ko_wiki)}"
assert "preface.md" in ko_files

valid_slugs = {"preface"}
for f in ko_chapters:
    valid_slugs.add(Path(f).stem)
for f in ko_wiki:
    valid_slugs.add(Path(f).stem)

cite_re = re.compile(r"\[@([a-zA-Z0-9_]+)\]")
link_re = re.compile(r"\[\[([a-z0-9-]+)(?:\|[^\]]+)?\]\]")
diag_re = re.compile(r"\{\{diagram:(D[1-6])\}\}")

unknown_cites = []
broken_links = []
diagrams_found = {"ko": {}, "en": {}}
used_bib_keys = {"ko": set(), "en": set()}
chapter_stats = []

for lang in ("ko", "en"):
    for rel in ko_files:
        p = CONTENT / lang / rel
        txt = p.read_text(encoding="utf-8")
        for m in cite_re.finditer(txt):
            k = m.group(1)
            if k not in valid_bib_keys:
                unknown_cites.append((lang, rel, k))
            else:
                used_bib_keys[lang].add(k)
        for m in link_re.finditer(txt):
            slug = m.group(1)
            if slug not in valid_slugs:
                broken_links.append((lang, rel, slug))
        for m in diag_re.finditer(txt):
            d = m.group(1)
            diagrams_found[lang].setdefault(d, []).append(rel)

print(f"1. File parity: PASS — KO={len(ko_files)}, EN={len(en_files)}, Total={len(ko_files)+len(en_files)} (1 preface + {len(ko_chapters)} chapters + {len(ko_wiki)} wiki per lang)")
print(f"2. Unregistered [@key] citations: {len(unknown_cites)}")
if unknown_cites:
    for item in unknown_cites:
        print("   UNKNOWN CITE:", item)
print(f"3. Broken [[slug]] links: {len(broken_links)}")
if broken_links:
    for item in broken_links:
        print("   BROKEN LINK:", item)

expected_diags = {f"D{i}" for i in range(1, 7)}
missing_ko = expected_diags - set(diagrams_found["ko"].keys())
missing_en = expected_diags - set(diagrams_found["en"].keys())
print(f"4. Diagrams D1-D6: KO={sorted(diagrams_found['ko'].items())}, EN={sorted(diagrams_found['en'].items())}")
print(f"   Missing diagrams: KO={missing_ko}, EN={missing_en}")
print(f"   Unique bibliography keys cited: KO={len(used_bib_keys['ko'])}/{len(valid_bib_keys)}, EN={len(used_bib_keys['en'])}/{len(valid_bib_keys)}")
print(f"   Uncited keys (KO): {sorted(valid_bib_keys - used_bib_keys['ko'])}")

print("\n5. Chapter & Preface length summary (excluding frontmatter):")
print("| File | KO chars | KO words | EN chars | EN words | Diagrams |")
print("|---|---:|---:|---:|---:|---|")
def body_only(t):
    parts = t.split("---", 2)
    return parts[2].strip() if len(parts) == 3 else t.strip()

for rel in ["preface.md"] + ko_chapters:
    tk = body_only((CONTENT / "ko" / rel).read_text(encoding="utf-8"))
    te = body_only((CONTENT / "en" / rel).read_text(encoding="utf-8"))
    ds = sorted(set(diag_re.findall(tk)))
    print(f"| {Path(rel).stem} | {len(tk):,} | {len(tk.split()):,} | {len(te):,} | {len(te.split()):,} | {', '.join(ds) or '-'} |")

wiki_ko_chars = [len(body_only((CONTENT / "ko" / f).read_text(encoding="utf-8"))) for f in ko_wiki]
wiki_en_words = [len(body_only((CONTENT / "en" / f).read_text(encoding="utf-8")).split()) for f in ko_wiki]
print(f"\nWiki 40 entries avg: KO {sum(wiki_ko_chars)//len(wiki_ko_chars)} chars (min {min(wiki_ko_chars)}, max {max(wiki_ko_chars)}) | EN {sum(wiki_en_words)//len(wiki_en_words)} words (min {min(wiki_en_words)}, max {max(wiki_en_words)})")

if unknown_cites or broken_links or missing_ko or missing_en:
    sys.exit(1)
print("\nALL CHECKS PASSED.")
