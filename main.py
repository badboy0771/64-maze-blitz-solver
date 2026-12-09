import os


def solve_one(grid, W, s, e):
    # Bidirectional BFS, level by level, strictly alternating sides, so the
    # first meeting found is a shortest path. One flat distance array: a
    # positive value is depth+1 from S, a negative one -(depth+1) from E,
    # 0 unvisited. The grid is padded with '#' so neighbours need no bounds
    # checks. Queues are plain lists with head indexes; neighbours unrolled.
    dist = [0] * len(grid)
    qs = [s]
    qe = [e]
    dist[s] = 1
    dist[e] = -1
    hs = he = 0
    ds = de = 0
    g = grid
    d = dist
    qsa = qs.append
    qea = qe.append
    while hs < len(qs) and he < len(qe):
        end = len(qs)
        nd = ds + 2
        while hs < end:
            u = qs[hs]
            hs += 1
            v = u - 1
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qsa(v)
                elif dv < 0:
                    return ds - dv
            v = u + 1
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qsa(v)
                elif dv < 0:
                    return ds - dv
            v = u - W
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qsa(v)
                elif dv < 0:
                    return ds - dv
            v = u + W
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qsa(v)
                elif dv < 0:
                    return ds - dv
        ds += 1
        end = len(qe)
        nd = -(de + 2)
        while he < end:
            u = qe[he]
            he += 1
            v = u - 1
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qea(v)
                elif dv > 0:
                    return dv + de
            v = u + 1
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qea(v)
                elif dv > 0:
                    return dv + de
            v = u - W
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qea(v)
                elif dv > 0:
                    return dv + de
            v = u + W
            if g[v] != 35:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    qea(v)
                elif dv > 0:
                    return dv + de
        de += 1
    return -1


def main():
    names = os.listdir('/input')
    if not names:
        return
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    # One C-level split over the whole input: tokens are T, then per maze
    # R, C and R row strings. No per-line decode or split.
    toks = data.split()
    t = int(toks[0])
    out = []
    i = 1
    for _ in range(t):
        R = int(toks[i])
        C = int(toks[i + 1])
        i += 2
        W = C + 2
        grid = bytearray(b'#' * ((R + 2) * W))
        s = e = -1
        for r in range(R):
            row = toks[i]
            i += 1
            base = (r + 1) * W + 1
            grid[base:base + C] = row
            j = row.find(b'S')
            if j >= 0:
                s = base + j
            j = row.find(b'E')
            if j >= 0:
                e = base + j
        out.append(str(solve_one(grid, W, s, e)))
    os.makedirs('/output', exist_ok=True)
    cid = name[:-3] if name.endswith('.in') else name
    with open('/output/' + cid + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
