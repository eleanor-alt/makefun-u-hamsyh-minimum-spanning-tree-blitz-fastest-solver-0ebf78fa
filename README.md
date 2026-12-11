# makefun-u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/eleanor-alt/makefun-u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/eleanor-alt/makefun-u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum spanning tree solver in pure Python: it reads the graph from the sole file in `/input`, writes the MST total weight (or `-1` when disconnected) to the matching file in `/output`, and handles loops, repeated edges, zero weights and weights up to 2^62 − 1 with exact integer arithmetic throughout.

## How it works

Kruskal's algorithm with union-find (union by size, endpoints compressed
straight to the root), stopping as soon as the tree has `n - 1` edges. The
speed comes from keeping every bulk step in C: the input's spaces and
newlines are translated to commas so the standard library's C JSON scanner
parses all integers in one pass (with a `split()` + `int()` fallback), edges
are built with `zip` over the flat integer list, and sorting uses
`operator.itemgetter` as the key. In the Kruskal scan, an edge whose
endpoints already share a parent — including every loop — is skipped with a
single comparison, which is the common case once one big component forms.
A single vertex answers `0`; fewer than `n - 1` edges, or a scan that ends
with the tree incomplete, answers `-1`.

## Run it

```sh
python3 main.py            # grading mode: /input/<id>.in -> /output/<id>.out
python3 main.py in.txt out.txt   # local mode with explicit paths
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=mfztwn6d&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
