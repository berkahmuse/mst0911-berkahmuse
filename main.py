"""Exact MST total via Prim's algorithm with a lazy binary heap.

Reads the single graph file in /input and writes the answer (the exact
minimum-spanning-tree total weight, or -1 when disconnected) to the
matching file in /output.
"""

import os
from heapq import heappop, heappush


def solve() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()

    # One flat list of ints beats an iterator of next() calls here:
    # indexing triples in a range loop is the cheapest parse in CPython.
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    adj = [[] for _ in range(n)]
    for i in range(2, 2 + 3 * m, 3):
        u = nums[i]
        v = nums[i + 1]
        if u != v:  # loops can never join a spanning tree
            w = nums[i + 2]
            adj[u].append((w, v))
            adj[v].append((w, u))

    if n == 1:
        answer = 0
    else:
        seen = bytearray(n)
        heap = [(0, 0)]
        total = 0
        taken = 0
        while heap:
            w, u = heappop(heap)
            if seen[u]:
                continue
            seen[u] = 1
            total += w
            taken += 1
            if taken == n:
                break
            for ew, v in adj[u]:
                if not seen[v]:
                    heappush(heap, (ew, v))
        answer = total if taken == n else -1

    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as fh:
        fh.write(f"{answer}\n")


if __name__ == "__main__":
    solve()
