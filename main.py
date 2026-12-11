"""Shortest Path Blitz: fastest exact solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
(MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the directories when set.)

Design: Dijkstra with a binary heap, once per distinct query source,
grouping the queries by source and stopping a source's search as soon as
every target asked from that source is settled. The graph is stored in
compressed sparse row form (flat head offsets plus flat head/tail arrays)
built with one counting pass. Distances live in one array shared by all
sources, guarded by a per-source stamp so no O(N) reset is ever needed.
All arithmetic is exact Python integer arithmetic; no floats anywhere,
so answers past 2**53 stay exact. Zero-weight edges and self-loops are
handled by plain Dijkstra (all weights are non-negative).
"""

import os
from heapq import heappop, heappush


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        raise SystemExit("no .in file in input dir")
    case_id = name[:-3]

    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]
    ans = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        base = 3
        for i in range(q):
            s = nums[base + 2 * i]
            t = nums[base + 2 * i + 1]
            if s == t:
                ans[i] = 0
    else:
        # ---- build CSR adjacency: head[u]..head[u+1] indexes edges of u ----
        deg = [0] * n
        base = 3
        for i in range(m):
            deg[nums[base + 3 * i]] += 1
        head = [0] * (n + 1)
        for u in range(n):
            head[u + 1] = head[u] + deg[u]
        to = [0] * m
        wt = [0] * m
        cur = head[:-1][:]  # next free slot per node (copy of head[0..n-1])
        for i in range(m):
            u = nums[base + 3 * i]
            k = cur[u]
            cur[u] = k + 1
            to[k] = nums[base + 3 * i + 1]
            wt[k] = nums[base + 3 * i + 2]

        # ---- group queries by source ----
        qbase = 3 + 3 * m
        by_src = {}
        for i in range(q):
            s = nums[qbase + 2 * i]
            t = nums[qbase + 2 * i + 1]
            if s == t:
                ans[i] = 0
            else:
                lst = by_src.get(s)
                if lst is None:
                    by_src[s] = [(t, i)]
                else:
                    lst.append((t, i))

        # ---- Dijkstra per distinct source, early stop ----
        dist = [0] * n
        seen = [0] * n
        mark = 0
        for s, qlist in by_src.items():
            mark += 1
            tgt = {}
            for t, i in qlist:
                lst = tgt.get(t)
                if lst is None:
                    tgt[t] = [i]
                else:
                    lst.append(i)
            rem = len(tgt)
            heap = [(0, s)]
            dist[s] = 0
            seen[s] = mark
            while heap and rem:
                d, u = heappop(heap)
                if seen[u] != mark or dist[u] != d:
                    continue
                hit = tgt.get(u)
                if hit is not None:
                    for i in hit:
                        ans[i] = d
                    rem -= 1
                    if rem == 0:
                        # Every target asked from this source is settled,
                        # so no remaining heap entry can improve an answer.
                        break
                nd_base = d
                for k in range(head[u], head[u + 1]):
                    v = to[k]
                    nd = nd_base + wt[k]
                    if seen[v] != mark or nd < dist[v]:
                        dist[v] = nd
                        seen[v] = mark
                        heappush(heap, (nd, v))

    out = "\n".join(str(a) for a in ans)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as fh:
        fh.write(out)
        fh.write("\n")


if __name__ == "__main__":
    solve()
