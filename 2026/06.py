from collections import defaultdict
from collections.abc import Callable

from utils.parsing import get_lines, read_file

GRAPH = dict[int, set[int]]
POINT = tuple[int, int]
FLIP = Callable[[int, int], tuple[int, int]]


def parse(lines: list[str]) -> GRAPH:
    G = defaultdict(set)
    for line in lines:
        us, _, vs = line.partition("-")
        u = int(us)
        for v in map(int, vs.split(",")):
            G[u].add(v)
            G[v].add(u)
    return G


def p1(G: GRAPH) -> int:
    q: set[int] = set()
    for u, vs in G.items():  # find the four corners of the grid
        if len(vs) == 2:
            q.add(u)

    vis = q.copy()
    while len(q) > 1:  # the last node added is the middle one (assuming square length is odd)
        temp = set()
        while q:
            v = q.pop()
            vis.add(v)
            for n in G[v]:
                if n not in vis:
                    temp.add(n)
        q = temp
    return q.pop()


def p2(G: GRAPH, calibrate: list[tuple[int, int, int]], final_light: int) -> str:
    L = int(len(G) ** 0.5)
    B = [[-1] * L for _ in range(L)]
    for u, vs in G.items():
        if len(vs) == 2:  # find any initial corner
            B[0][0] = u
            ni, nj = (n for n in vs if len(G[n]) == 3)
            break

    # re-construct the board
    I = {u: (0, 0)}
    for j in range(1, L):  # top edge
        B[0][j] = nj
        I[nj] = (0, j)
        (nj,) = [n for n in G[nj] if len(G[n]) <= 3 and n not in I]
    for i in range(1, L):  # left edge
        B[i][0] = ni
        I[ni] = (i, 0)
        (ni,) = [n for n in G[ni] if len(G[n]) <= 3 and n not in I]
    for i in range(1, L):
        for j in range(1, L):
            ns = G[B[i - 1][j]] & G[B[i][j - 1]]
            n = next(iter(t for t in ns if t not in I))
            B[i][j] = n
            I[n] = (i, j)

    def flip_ident(i: int, j: int) -> POINT:
        return i, j

    def flip_hor(i: int, j: int) -> POINT:
        return i, L - j

    def flip_diag(i: int, j: int) -> POINT:
        return j, i

    def rotate(i: int, j: int) -> POINT:
        return j, L - 1 - i

    def test(k: int, flip_f: FLIP) -> POINT | None:
        deltas = []
        for n, gi, gj in calibrate:
            i, j = flip_f(*I[n])
            for _ in range(k):
                i, j = rotate(i, j)
            deltas.append((gi - i, gj - j))
        if all(deltas[0] == d for d in deltas[1:]):
            return gi - i, gj - j
        return

    for k in range(4):
        for f in [flip_ident, flip_hor, flip_diag]:
            if delta := test(k, f):
                i, j = f(*I[final_light])
                di, dj = delta
                for _ in range(k):
                    i, j = rotate(i, j)
                return f"{i + di},{j + dj}"
    return "not found"


if __name__ == "__main__":
    do_sample = True

    if do_sample:
        data = read_file("2026/samples/06.in")
        lines = get_lines(data)
        G = parse(lines)
        print(f"part 1: {p1(G)}")
        print(f"part 2: {p2(G, [(1, 11, 20), (2, 10, 22), (3, 12, 20)], 7)}")
    else:
        data = read_file("2026/ins/06.in")
        lines = get_lines(data)
        G = parse(lines)
        print(f"part 1: {p1(G)}")
        print(f"part 2: {p2(G, [(1, 47, 30), (2, 29, 59), (3, 56, 35)], 2026)}")
