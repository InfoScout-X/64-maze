import os
from collections import deque

WALL = 35  # ord('#')


def solve_one(g, rows, cols, s, e):
    n = rows * cols
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    qs = deque([s])
    qe = deque([e])
    ls = 0
    le = 0
    last_row = n - cols
    while qs and qe:
        # expand one level from the start side (BFS layer)
        ls += 1
        for _ in range(len(qs)):
            u = qs.popleft()
            c = u % cols
            if u >= cols:
                v = u - cols
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return ls + de[v]
                    ds[v] = ls
                    qs.append(v)
            if u < last_row:
                v = u + cols
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return ls + de[v]
                    ds[v] = ls
                    qs.append(v)
            if c > 0:
                v = u - 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return ls + de[v]
                    ds[v] = ls
                    qs.append(v)
            if c < cols - 1:
                v = u + 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return ls + de[v]
                    ds[v] = ls
                    qs.append(v)
        if not qs or not qe:
            break
        # expand one level from the exit side (BFS layer)
        le += 1
        for _ in range(len(qe)):
            u = qe.popleft()
            c = u % cols
            if u >= cols:
                v = u - cols
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return le + ds[v]
                    de[v] = le
                    qe.append(v)
            if u < last_row:
                v = u + cols
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return le + ds[v]
                    de[v] = le
                    qe.append(v)
            if c > 0:
                v = u - 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return le + ds[v]
                    de[v] = le
                    qe.append(v)
            if c < cols - 1:
                v = u + 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return le + ds[v]
                    de[v] = le
                    qe.append(v)
    return -1


def main():
    in_dir = "/input"
    fname = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            fname = f
            break
    with open(os.path.join(in_dir, fname), "rb") as fh:
        lines = fh.read().splitlines()
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = lines[idx].split()
        rows, cols = int(r), int(c)
        idx += 1
        g = b"".join(lines[idx:idx + rows])
        idx += rows
        s = g.find(b"S")
        e = g.find(b"E")
        out.append(str(solve_one(g, rows, cols, s, e)))
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", fname[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
