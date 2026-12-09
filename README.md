[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/AndryXSad/shortest-path-blitz-01/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/AndryXSad/shortest-path-blitz-01/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — Fastest Solver

Entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun.

`main.py` answers single-source shortest path queries on large sparse
directed graphs with non-negative integer edge weights. It reads one case
from `/input/<id>.in` and writes one exact integer answer per query to
`/output/<id>.out` (`-1` when unreachable).

## How it works

- Dijkstra with a binary heap (`heapq`), run once per distinct query
  source, with queries grouped by source.
- Early stop: a source's search ends as soon as every target asked from
  that source is settled.
- The graph is stored in compressed sparse row form (flat head offsets
  plus flat head/tail arrays) built with one counting pass.
- Distances live in a single array shared by all sources, guarded by a
  per-source stamp, so no O(N) reset is ever needed.
- All arithmetic is exact Python integer arithmetic — no floats — so
  answers past 2^53 stay exact. Zero-weight edges, self-loops and
  parallel edges are handled by plain Dijkstra.

## Local results

All 4 public examples pass. On synthetic max-size cases (25,000 nodes /
60,000 edges / 50,000 queries) it runs in ~0.4 s wall time on this
machine, and ~0.13 s on a hidden-test-sized random graph — well inside
the 1.65 s cap (reference: 0.46–0.71 s on tests twice this size).
