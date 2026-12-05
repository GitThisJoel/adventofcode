from utils.parsing import get_lines, read_file


def _solve(code: str) -> int:
    colors = set(code)
    if len(colors) < 2 or ("?" in colors and len(colors) <= 2):
        return 1

    inds = [(i, c) for i, c in enumerate(code) if c != "?"]
    L = len(colors - {"?"})  # min seq length is #(unique colors)
    while L < len(code):
        stop = False
        for i, c in inds:
            j = i % L
            while j < len(code) and not stop:
                if code[j] not in {"?", c}:
                    stop = True
                j += L
            if stop:  # all 'c's needs to pass
                break
        if not stop:  # all pass
            return L
        L += 1
    return L


def solve(code: str):
    colors = set(code) - {"?"}
    for L in range(max(1, len(colors)), len(code) + 1):
        if all(len(set(code[r::L]) - {"?"}) <= 1 for r in range(L)):
            return L
    return L


def p1(data: str) -> int:
    return sum(solve(code) for code in get_lines(data))


def p2(data: str) -> int:
    return solve("".join(get_lines(data)))


if __name__ == "__main__":
    data = read_file("2026/samples/04.in")
    data = read_file("2026/ins/04.in")

    print(f"part 1: {p1(data)}")
    print(f"part 2: {p2(data)}")
