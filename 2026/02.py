from utils.parsing import read_file

ROYGBV = "roygbv"
L = len(ROYGBV)
dists: dict[tuple[str, str], int] = {}
for i in range(L):
    for j in range(i, L):
        # i <= j
        # - i -> j: moving to the left
        # - i <- j: moving to the right
        if i == j:
            dists[(ROYGBV[i], ROYGBV[j])] = L
            continue
        dists[(ROYGBV[i], ROYGBV[j])] = j - i
        dists[(ROYGBV[j], ROYGBV[i])] = L - (j - i)


def run_program(program: str) -> int:
    ans = dists[("r", program[0])]
    prev = program[0]
    for c in program[1:]:
        ans += dists[(prev, c)]
        prev = c
    return ans


def p1(data: str) -> int:
    return run_program(data)


def p2(data: str) -> int:
    order, prev = "", "r"
    left = [c for c in ROYGBV]
    while left:
        m = mi = -1
        for i in range(len(left)):
            t = dists[(prev, left[i])]
            if t > m:
                m = t
                mi = i
        order += left.pop(mi)
    program = "".join(sorted(data, key=lambda c: order.index(c)))
    return run_program(program)


if __name__ == "__main__":
    # sample programs
    # for r in ["obbvb", "roygbv", "vbgyor", "vvvvvv"]:
    #     print(f"part 1: {p1(r)}")
    # for r in ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]:
    #     print(f"part 2: {p2(r)}")

    data = read_file("2026/ins/02.in")
    print(f"part 1: {p1(data)}")
    print(f"part 2: {p2(data)}")
