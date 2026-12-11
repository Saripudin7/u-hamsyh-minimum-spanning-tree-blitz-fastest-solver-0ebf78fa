"""Exact minimum spanning tree solver (Kruskal's algorithm).

Reads one undirected weighted graph from /input/<id>.in and writes the
total weight of its minimum spanning tree, or -1 when the graph is not
connected, to /output/<id>.out.

Input format: first line ``n m`` (vertex count, edge count), then exactly
``m`` lines ``u v w`` with 0-based vertices and 0 <= w < 2**62.  Loops and
repeated edges may occur.  A one-vertex graph is connected, answer 0.

Only the Python standard library is used.  The program is deterministic:
the same input always produces the same output bytes.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Return the MST total weight of the graph in ``data`` (bytes), or -1."""
    # First line only: n and m.  split(None, 2) stops after two fields.
    head = data.split(None, 2)
    n = int(head[0])
    if n == 1:
        # A single vertex is connected whatever the (loop) edges are.
        return 0
    m = int(head[1])
    if m == 0:
        return -1

    # Fast C-level parse: every remaining token is one integer.
    it = iter(map(int, data.split()))
    next(it)  # n
    next(it)  # m
    # Pack each edge into one int, weight in the high bits, so the sort
    # compares plain ints (C-level) instead of tuples: (w << 32) | (u << 16) | v.
    # Vertices fit in 16 bits (n <= 50000) and weights in 62 bits.
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        w = e >> 32
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        # Find with path halving, inlined for speed.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # Union by size; loops (ru == rv) are skipped naturally.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = sorted(name for name in os.listdir(INPUT_DIR)
                   if name.endswith(".in"))
    in_name = names[0]
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
