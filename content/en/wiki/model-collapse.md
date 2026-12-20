---
title: "Model Collapse"
slug: "model-collapse"
lang: "en"
category: "Collaboration & Distortion"
chapters: ["ch02-bottlenecks-and-slop"]
---

# Model Collapse

> **Definition:** Degenerative loss of distribution tails and output fidelity when generative models are recursively trained on synthetic outputs of earlier generations ([@shumailov2024], [@shumailov2023]).

## Role in This Book
Used in Chapter 2 strictly as a structural analogy for organizational summary regression, explicitly balanced by Gerstgrasser et al. ([@gerstgrasser2024]) showing collapse depends on replacing rather than accumulating real data.

## Architectural Trade-Offs and Practical Pitfalls
Conflating training-time weight collapse with inference-time prose chains is a common category error; the operational takeaway is preserving primary-source accumulation alongside summaries.

## Related Chapters
- [[ch02-bottlenecks-and-slop]]

## Related Wiki Entries
- [[ai-slop]]
- [[provenance]]

## References
[@shumailov2024], [@shumailov2023], [@gerstgrasser2024]
