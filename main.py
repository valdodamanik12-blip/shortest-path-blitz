"""Shortest Path Blitz — fastest exact solver.

Reads the single case file in /input, writes answers to /output.
For each query (s, t): the least total weight of a directed path from s
to t, or -1 when t is unreachable from s. Weights are non-negative
integers (0 allowed); answers are exact integers (Python int, no floats).

Method: group queries by source, run Dijkstra (binary heap) once per
distinct source, stopping as soon as every target of that source is
settled. s == t answers 0 without searching.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    names = os.listdir("/input")
    in_name = names[0]
    with open(os.path.join("/input", in_name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source: source -> {target: [query indices]}
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [INF] * n
    pop = heappop
    push = heappush

    for s, tgts in by_src.items():
        remaining = len(tgts)
        # s == t answers 0 immediately, no search needed.
        if s in tgts:
            for qi in tgts.pop(s):
                ans[qi] = 0
            remaining -= 1
            if remaining == 0:
                continue
        dist[s] = 0
        heap = [(0, s)]
        touched = [s]
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            lst = tgts.get(u)
            if lst is not None:
                for qi in lst:
                    ans[qi] = du
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in touched:
            dist[v] = INF

    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    with open(os.path.join("/output", out_name), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
