+++
name = "nix-man-glossary-directed-acyclic-graph"
description = "nix 2.35.6+jobserver (live) glossary: directed-acyclic-graph -- A directed acyclic graph (DAG) is graph whose edges are given a direction (\"a to b\" is not the same edge as \"b to a\"), and for which no possible path (created by joining together edges) forms a cycle."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# glossary: directed-acyclic-graph

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/glossary.md`

- [directed acyclic graph]{#gloss-directed-acyclic-graph}

  A [directed acyclic graph](https://en.wikipedia.org/wiki/Directed_acyclic_graph) (DAG) is graph whose edges are given a direction ("a to b" is not the same edge as "b to a"), and for which no possible path (created by joining together edges) forms a cycle.

  DAGs are very important to Nix.
  In particular, the non-self-[references][reference] of [store object][store object] form a cycle.
