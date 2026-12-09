"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads one batch file from /input/<id>.in and writes one answer line per maze
to /output/<id>.out. Each maze: R C, then R rows of '.', '#', 'S', 'E'.
Answer: minimum 4-directional steps from S to E, or -1 if unreachable.

Method: bidirectional breadth-first search, layer by layer, over a flat grid
padded with walls. Both searches expand one full layer at a time; a layer
that meets the other side returns the smallest meeting distance found in
that layer, which is exact: any shorter path would have to cross an edge
whose nearer endpoint is discovered in that same layer with a smaller
meeting distance. Expanding the smaller frontier first keeps the work close
to the two pockets around S and E instead of flooding the whole grid, which
is what makes long corridors and unreachable pockets cheap. No diagonal
moves, no wrapping: the wall padding blocks both.
"""

import os
import sys

WALL = 35  # ord('#')


def solve(rows, r_count, c_count):
    """Shortest S->E steps for one maze, or -1."""
    w = c_count + 2
    n = (r_count + 2) * w
    grid = bytearray(b"#" * n)
    start = -1
    end = -1
    for i in range(r_count):
        row = rows[i]
        base = (i + 1) * w + 1
        grid[base:base + c_count] = row
        j = row.find(b"S")
        if j >= 0:
            start = base + j
        j = row.find(b"E")
        if j >= 0:
            end = base + j

    ds = [-1] * n
    de = [-1] * n
    ds[start] = 0
    de[end] = 0
    front_s = [start]
    front_e = [end]
    depth_s = 0
    depth_e = 0
    g = grid

    while front_s and front_e:
        if len(front_s) <= len(front_e):
            depth_s += 1
            nxt = []
            append = nxt.append
            best = -1
            for u in front_s:
                v = u - 1
                if ds[v] < 0 and g[v] != WALL:
                    ds[v] = depth_s
                    if de[v] >= 0:
                        m = depth_s + de[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
                v = u + 1
                if ds[v] < 0 and g[v] != WALL:
                    ds[v] = depth_s
                    if de[v] >= 0:
                        m = depth_s + de[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
                v = u - w
                if ds[v] < 0 and g[v] != WALL:
                    ds[v] = depth_s
                    if de[v] >= 0:
                        m = depth_s + de[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
                v = u + w
                if ds[v] < 0 and g[v] != WALL:
                    ds[v] = depth_s
                    if de[v] >= 0:
                        m = depth_s + de[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
            if best >= 0:
                return best
            front_s = nxt
        else:
            depth_e += 1
            nxt = []
            append = nxt.append
            best = -1
            for u in front_e:
                v = u - 1
                if de[v] < 0 and g[v] != WALL:
                    de[v] = depth_e
                    if ds[v] >= 0:
                        m = depth_e + ds[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
                v = u + 1
                if de[v] < 0 and g[v] != WALL:
                    de[v] = depth_e
                    if ds[v] >= 0:
                        m = depth_e + ds[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
                v = u - w
                if de[v] < 0 and g[v] != WALL:
                    de[v] = depth_e
                    if ds[v] >= 0:
                        m = depth_e + ds[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
                v = u + w
                if de[v] < 0 and g[v] != WALL:
                    de[v] = depth_e
                    if ds[v] >= 0:
                        m = depth_e + ds[v]
                        if best < 0 or m < best:
                            best = m
                    append(v)
            if best >= 0:
                return best
            front_e = nxt
    return -1


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    elif os.path.isdir("/input"):
        names = sorted(os.listdir("/input"))
        in_path = os.path.join("/input", names[0])
        base = names[0]
        if base.endswith(".in"):
            base = base[:-3] + ".out"
        else:
            base = base + ".out"
        out_path = os.path.join("/output", base)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(run(data))
        return

    with open(in_path, "rb") as f:
        data = f.read()
    result = run(data)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(result.encode())


def run(data):
    toks = data.split()
    t = int(toks[0])
    p = 1
    out = []
    for _ in range(t):
        r_count = int(toks[p])
        c_count = int(toks[p + 1])
        p += 2
        rows = toks[p:p + r_count]
        p += r_count
        out.append(str(solve(rows, r_count, c_count)))
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    main(sys.argv)
