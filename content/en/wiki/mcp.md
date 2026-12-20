---
title: "Model Context Protocol (MCP)"
slug: "mcp"
lang: "en"
category: "Protocols & Standards"
chapters: ["ch07-transport-and-identity"]
---

# Model Context Protocol (MCP)

> **Definition:** A standardized protocol (2026-07-28 specification) connecting LLM agents to local and remote tools, data resources, and prompt templates ([@mcp]).

## Role in This Book
Positioned in Chapters 7 and 9 as the agent-to-tool layer—orthogonal to cross-principal E2EE messaging and information-flow governance.

## Architectural Trade-Offs and Practical Pitfalls
Greatly simplifies tool integration, but because MCP does not enforce cross-owner IFC labels, external peer-room sessions must deny local MCP tool access by default ([@botark_i195]).

## Related Chapters
- [[ch07-transport-and-identity]]

## Related Wiki Entries
- [[a2a]]
- [[anp]]
- [[peer-room-isolation]]

## References
[@mcp], [@ehtesham2025], [@botark_i195]
