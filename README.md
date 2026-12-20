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

## Contributing / PRs Welcome (기여 및 PR 환영)

Pull requests and issues are welcome—whether you want to fix a technical inaccuracy, add a missing failure mode or reference, refine a wiki entry, or improve the EN/KO text.

- Edit sources under `content/{en,ko}/` (and `research/bibliography.json` for new citations), then run the rebuild/verify commands above before opening a PR.
- Not sure where a topic fits? Opening an issue with feedback or a suggested section is just as welcome.

기술적 오류 수정, 누락된 실패 사례·레퍼런스 추가, 위키 항목 보완, 한·영 문장 다듬기 등 어떤 형태의 PR과 이슈든 환영합니다. `content/{en,ko}/` 원고를 수정한 뒤 위 빌드·검증 명령으로 확인해 PR을 열어주세요.
