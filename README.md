# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Saripudin7/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Saripudin7/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum spanning tree solver in Python 3.13 (standard library only),
written for the make.fun bounty
[u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## What it does

Reads one undirected weighted graph from `/input/<id>.in` and writes the total
weight of its minimum spanning tree — or `-1` when the graph is not connected —
to `/output/<id>.out`. A one-vertex graph is connected, answer `0`.

Input format: first line `n m` (vertex count, edge count), then exactly `m`
lines `u v w` with 0-based vertices and `0 <= w < 2**62`. Loops and repeated
edges may occur; weights are exact integers (no floating point), so answers
past 2^63 are written in full.

## Algorithm

Kruskal's algorithm, tuned for speed:

- The whole file is parsed with C-level `bytes.split()` + `map(int, ...)`.
- Each edge is packed into a single integer, `(w << 32) | (u << 16) | v`,
  so sorting orders edges by weight with plain integer comparison.
- Union-find with path halving and union by size, inlined in the main loop.
- Stops as soon as `n - 1` tree edges are taken (a big win on dense graphs).

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
