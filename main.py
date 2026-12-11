"""Minimum Spanning Tree Blitz — fast exact MST solver.

Reads one graph from /input/<id>.in, writes the MST total weight (or -1
when disconnected) to /output/<id>.out.

Algorithm: Kruskal with union-find (path halving + union by size).
Parsing is the hot path at the limits (n <= 50,000, m <= 100,000), so the
whole input is split and converted with the C-level map(int, ...), edges
are built with slice/zip (no Python-level per-edge loop), and sorted as
(w, u, v) tuples with the builtin sort. Python 3.13, standard library only.
"""

import os
from operator import itemgetter

_weight = itemgetter(2)


def main():
    names = os.listdir("/input")
    in_name = names[0]
    in_path = "/input/" + in_name

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m == 0 or m < n - 1:
        # Fewer than n-1 edges can never connect n vertices.
        answer = -1
    else:
        # Edges as (u, v, w), sorted by weight only. Sorting by key avoids
        # comparing the endpoints on the (very common) equal-weight ties,
        # which is much faster than sorting (w, u, v) tuples outright.
        edges = list(zip(nums[2::3], nums[3::3], nums[4::3]))
        edges.sort(key=_weight)

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1

        for u, v, w in edges:
            if u == v:
                # A loop can never join a spanning tree.
                continue
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_name, "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
