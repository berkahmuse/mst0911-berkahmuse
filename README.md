# Minimum Spanning Tree Blitz — Prim lazy-heap solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/berkahmuse/mst0911-berkahmuse/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/berkahmuse/mst0911-berkahmuse/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree total for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Approach

Prim's algorithm with a lazy binary heap over an adjacency list:

- The single graph file in `/input` is read as bytes and parsed in one
  flat `list(map(int, data.split()))` pass; edges are then indexed as
  triples, which is the cheapest exact parse in CPython.
- Self-loops are dropped while building the adjacency list (they can
  never join a spanning tree); parallel edges are kept.
- The heap holds candidate edges `(weight, vertex)`; stale entries for
  already-taken vertices are skipped on pop (lazy deletion), so no
  decrease-key is needed.
- Weights up to `2^62 - 1` and totals beyond `2^63` stay exact in
  Python integers. A disconnected graph writes `-1`; a single vertex
  writes `0`.
- The answer is written to `/output/<id>.out`.

## Verification

- All 7 public examples (including the practice case) reproduce the
  reference outputs byte-identically.
- 247 randomized and edge cases (loops, parallel edges, zero and
  near-`2^62` weights, disconnected graphs, single vertex) match an
  independent Kruskal implementation with 0 mismatches.
