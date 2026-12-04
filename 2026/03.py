from utils.parsing import get_lines, read_file

POSITIONS = dict[int, set[int]]


def find_trees(board: list[str]) -> tuple[POSITIONS, set[tuple[int, int]]]:
    R, C = len(board), len(board[0])
    rows = {i: set() for i in range(R)}
    trees = set()

    for i in range(R):
        for j in range(C):
            if board[i][j] == "#":
                rows[i].add(j)  # cols in a row
                trees.add((i, j))
    return rows, trees


def p1(data: str) -> int:
    rows, trees = find_trees(get_lines(data))
    ans = 0
    for i, j in trees:
        for oj in rows[i]:
            if oj <= j:
                continue
            d = oj - j
            e = all((i + di, j + dj) in trees for di, dj in [(d, 0), (0, d), (d, d)])
            ans += 1 if e else 0
    return ans


def p2(data: str) -> int:
    board = get_lines(data)
    rows, trees = find_trees(board)
    ans = 0
    for i, j in trees:
        for oi in range(i, len(board)):
            if oi not in rows:
                continue
            for oj in rows[oi]:
                if oj <= j:
                    continue
                di, dj = oi - i, oj - j
                e = True
                ti, tj = i, j
                for dti, dtj in [(di, dj), (dj, -di), (-di, -dj)]:
                    ti += dti
                    tj += dtj
                    if not (ti, tj) in trees:
                        e = False
                        break
                ans += 1 if e else 0
    return ans


if __name__ == "__main__":
    data = read_file("2026/samples/03.in")
    data = read_file("2026/ins/03.in")

    print(f"part 1: {p1(data)}")  # 318
    print(f"part 2: {p2(data)}")  # 1284
