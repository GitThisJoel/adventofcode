from collections import Counter

from utils.parsing import get_ints, read_file


def p1(data: str) -> int:
    ls = get_ints(data)
    ans = 1
    for v, _ in Counter(ls).most_common(3):
        ans *= v
    return ans


def p2(data: str) -> int:
    ls = get_ints(data)
    ans = 1
    for v, _ in sorted(Counter(ls).items(), key=lambda t: t[1])[:3]:
        ans *= v
    return ans


if __name__ == "__main__":
    data = read_file("2026/samples/01.in")
    data = read_file("2026/ins/01.in")

    print(f"part 1: {p1(data)}")
    print(f"part 2: {p2(data)}")
