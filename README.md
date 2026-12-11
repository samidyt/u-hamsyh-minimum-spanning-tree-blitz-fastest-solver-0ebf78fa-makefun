# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-makefun

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/samidyt/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/samidyt/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum spanning tree solver for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on [make.fun](https://make.fun).

## What it does

Reads one undirected weighted graph and writes the total weight of its minimum spanning tree, or `-1` when the graph is not connected. A single vertex answers `0`.

## Run it

```sh
python3 main.py
```

The entry reads the graph from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`. Standard input is closed and standard output is not read. Input format: the first line holds `n` (vertices) and `m` (edges); each of the next `m` lines holds `u v w`, an undirected edge between vertices `u` and `v` (numbered `0` to `n - 1`) of weight `w`, where `0 <= w < 2^62`.

## How it works

Kruskal's algorithm with a union-find (path halving + union by size), tuned for speed at the limits (`n <= 50,000`, `m <= 100,000`):

- the whole input is parsed with the C-level `map(int, data.split())`;
- edges are built with slice/`zip` (no Python-level per-edge loop) and sorted as `(weight, u, v)` tuples with the builtin sort;
- self-loops are skipped before any find, and the loop breaks as soon as `n - 1` tree edges are taken;
- exact Python integers throughout, so weights up to `2^62 - 1` and totals past `2^63` stay exact.

Python 3.13, standard library only.
