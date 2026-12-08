import math

from utils.parsing import get_lines, read_file


def parse(data: str) -> tuple[str, int, int]:
    lines = get_lines(data)
    seed, start, length = [line.split(": ")[1] for line in lines]
    return seed, int(start), int(length)


def naive(data: str) -> str:
    s, start, length = parse(data)
    i = 1
    t = [s]
    while len(s) < (start + length):
        s += s[i - 1 : 2 * i - 1][::-1]
        t.append(s[i - 1 : 2 * i - 1][::-1])
        i += 1
    return s[start - 1 : start - 1 + length]


def solve(data: str, offset: int) -> str:
    seed, start, length = parse(data)
    start += offset
    L = len(seed)
    out = ""
    for n in range(start - 1, start + length - 1):
        while n >= L:  # while not in seed
            level = (1 + math.isqrt(-7 + 8 * (n - L + 1))) // 2  # 1-indexed func
            e = (level + 1) * level // 2 - 1 + L  # end ind for level
            n = level + e - n - 1  # new ind
        out += seed[n]
    return out


def p1(data: str) -> str:
    return solve(data, 0)


def p2(data: str) -> str:
    return solve(data, 100_000_000_000_000)


if __name__ == "__main__":
    data = read_file("2026/samples/08.in")
    data = read_file("2026/ins/08.in")

    print(f"part 1: {p1(data)}")
    print(f"part 2: {p2(data)}")
