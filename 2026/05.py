from utils.parsing import read_file


def parse(data: str) -> list[str]:
    return [op[1:-1] for op in data.split()]


def apply(op: str, v: int) -> int:
    if op == "oct":
        v = int(oct(v).partition("o")[-1])
    elif op == "bksp":
        v //= 10
    elif op[0] == "/":
        v //= int(op[1:])
    elif op[0] == "*":
        v *= int(op[1:])
    elif "->" in op:
        f, t = map(str, op.split("->"))
        v = int(str(v).replace(f, t))
    elif op.isdigit():
        v = int(op) if v == 0 else v * 10 + int(op)
    else:
        raise ValueError(f"Unknown {op=}")
    return v


def p1(data: str) -> int:
    ops = parse(data)
    presses = 3
    vs = {0}
    for p in range(presses):
        new_vs = vs.copy()
        for v in vs:
            for op in ops:
                new_vs.add(apply(op, v))
        vs = new_vs
    return sum(vs)


def p2(data: str) -> int:
    ops = parse(data)
    vs = set()
    new = {0}
    while len(new) > 0:
        vs = vs | new
        temp = set()
        for v in new:
            for op in ops:
                w = apply(op, v)
                if w > 9999 or w in vs:
                    continue
                temp.add(w)
        new = temp
    return sum(vs)


if __name__ == "__main__":
    data = read_file("2026/samples/05.in")
    data = read_file("2026/ins/05.in")

    print(f"part 1: {p1(data)}")
    print(f"part 2: {p2(data)}")
