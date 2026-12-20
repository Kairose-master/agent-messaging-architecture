---
title: "Lattice Model"
slug: "lattice-model"
lang: "en"
category: "Information Flow Control"
chapters: ["ch04-classical-ifc"]
---

# Lattice Model

> **Definition:** An algebraic formulation $langle mathcal{L}, sqsubseteq, sqcup, sqcap 
angle$ modeling permitted information flows and label combinations across security classes ([@denning1976]).

## Role in This Book
Supplies Chapter 4 with the notation for incomparable compartments (e.g., Client A and Client B contexts whose join $C_A \sqcup C_B$ flows into neither room).

## Architectural Trade-Offs and Practical Pitfalls
Fine-grained compartment lattices scale poorly in user-facing policy management; practical runtimes keep compartment sets coarse and gate cross-compartment flows explicitly.

## Related Chapters
- [[ch04-classical-ifc]]

## Related Wiki Entries
- [[information-flow-control]]
- [[bell-lapadula]]
- [[difc]]

## References
[@denning1976]
