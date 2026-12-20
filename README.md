# Agent Messaging Architecture (에이전트 메시징 아키텍처)

Bilingual (EN / KO) technical monograph & cross-linked wiki on multi-principal agentic messaging: information flow control (Bell–LaPadula, Biba, DIFC), read/write session separation, explicit declassification, auditable causal logs, cryptographic attribution (Noise XX + owner-signed rosters), and case study analysis of BotArk PeerSync.

- **Live Wiki (English):** https://kairose-master.github.io/agent-messaging-architecture/en/
- **라이브 위키 (한국어):** https://kairose-master.github.io/agent-messaging-architecture/ko/

## Repository Layout

- `content/{en,ko}/` — 100 Markdown sources (Preface, Chapters 1–9, 40 Wiki concept entries per language)
- `figures/` — 12 custom theme-aware SVG architecture diagrams (D1–D6 × EN/KO)
- `research/` — 56 verified primary references (`bibliography.json`, `verified_papers.md`) and public BotArk PeerSync notes
- `scripts/` — Diagram generator, static wiki builder, content/site verifiers, Playwright QA script
- `docs/` — Built static site deployed via GitHub Pages (109 HTML pages, search indices, inline SVGs)

## Rebuild Locally

```bash
python3 scripts/generate_diagrams.py
python3 scripts/build_site.py
python3 scripts/verify_content.py
python3 scripts/verify_site.py
```
