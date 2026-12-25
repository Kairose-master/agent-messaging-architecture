# Agent Messaging Architecture (에이전트 메시징 아키텍처)

Bilingual (EN / KO) technical monograph & cross-linked wiki on multi-principal agentic messaging: information flow control (Bell–LaPadula, Biba, DIFC), read/write session separation, explicit declassification, auditable causal logs, cryptographic attribution (Noise XX + owner-signed rosters), and case study analysis of BotArk PeerSync.

- **Live Wiki (English):** https://kairose-master.github.io/agent-messaging-architecture/en/
- **라이브 위키 (한국어):** https://kairose-master.github.io/agent-messaging-architecture/ko/

## Companion Repositories (동반 저장소)

Public companion research and experiments that build on this wiki:

- **[Agent IFC Boundaries](https://github.com/Kairose-master/agent-ifc-boundaries)** — *Enforcing Information Flow in Multi-Principal LLM Agents: Release Planning under Joint Observation*, pre-review manuscript, 3rd edition (42 pages). [Paper PDF](https://github.com/Kairose-master/agent-ifc-boundaries/blob/main/paper/agent-ifc-boundaries.pdf) · [Manuscript (KO, with English abstract)](https://github.com/Kairose-master/agent-ifc-boundaries/blob/main/paper/manuscript.ko.md)
- **[Agent Message Lab](https://github.com/Kairose-master/agent-message-lab)** — local BotArk-based workbench for joint disclosure, agent handoff, approval reuse, and provenance experiments. [Standalone HTML](https://github.com/Kairose-master/agent-message-lab/blob/main/standalone/Agent-Message-Lab/) · [Novelty & reproduction study PDF (KO)](https://github.com/Kairose-master/agent-message-lab/blob/main/research/agent-message-lab-novelty.pdf) · [Study manuscript (KO)](https://github.com/Kairose-master/agent-message-lab/blob/main/research/novelty.ko.md)
- **[Universal AI Gateway](https://github.com/Kairose-master/universal-ai-gateway)** — MIT-licensed gateway implementing BLP/Biba labels, session taint, read/write session separation, Ed25519 T2 approvals, single-use capabilities, x402 payment binding, and a local mesh gateway node. [Architecture link & mapping (KO/EN summary)](https://github.com/Kairose-master/universal-ai-gateway/blob/main/docs/agent-messaging-link.md) · [Case study wiki (KO)](https://kairose-master.github.io/agent-messaging-architecture/ko/wiki/universal-ai-gateway/) · [EN](https://kairose-master.github.io/agent-messaging-architecture/en/wiki/universal-ai-gateway/)

이 위키를 바탕으로 한 공개 동반 연구·실험 저장소입니다. 요약은 6장 §6.8, 8장 §8.8, 9장 §9.5(영문판 동일 위치)에 정리했습니다. 최초성·재현 검토는 제3판 명제 4의 독립된 수학적 최초성 주장을 철회합니다.

## Repository Layout

- `content/{en,ko}/` — 154 Markdown sources (Preface, Chapters 1–9, 67 Wiki concept entries per language)
- `figures/` — 12 custom theme-aware SVG architecture diagrams (D1–D6 × EN/KO)
- `research/` — 60 verified references (`bibliography.json`, `verified_papers.md`): primary literature and standards, public BotArk PeerSync notes, and the companion repositories below
- `scripts/` — Diagram generator, static wiki builder, content/site verifiers, Playwright QA script
- `docs/` — Built static site deployed via GitHub Pages (163 HTML pages, search indices, inline SVGs)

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
