import z3
from parse import parse
from z3 import Real, Solver

from utils.parsing import get_lines, read_file

VARIABLES = {}


def add_and_get_var(N: str):
    if N not in VARIABLES:
        VARIABLES[N] = (Real(f"{N}_i"), Real(f"{N}_j"))
    return VARIABLES[N]


def create_solver(data: str) -> Solver:
    solver = Solver()
    for line in get_lines(data):
        if "at" in line:
            res = parse("{:l} is at {:d},{:d}", line)
            assert res is not None
            (N, i, j) = res
            vi, vj = add_and_get_var(N)
            solver.add(vi == i)
            solver.add(vj == j)
        elif "from" in line:
            res = parse("{:l} is {:d},{:d} from {:l}", line)
            assert res is not None
            (N, di, dj, O) = res
            vi_n, vj_n = add_and_get_var(N)
            vi_o, vj_o = add_and_get_var(O)
            solver.add(vi_n == vi_o + di)
            solver.add(vj_n == vj_o + dj)
        elif "between" in line:
            res = parse("{:l} is between {:l} and {:l}", line)
            assert res is not None
            (N, O1, O2) = res
            vi_n, vj_n = add_and_get_var(N)
            vi_o1, vj_o1 = add_and_get_var(O1)
            vi_o2, vj_o2 = add_and_get_var(O2)
            solver.add(vi_n == (vi_o1 + vi_o2) / 2)
            solver.add(vj_n == (vj_o1 + vj_o2) / 2)
    return solver


def find(target: str, solver: Solver) -> str:
    ti, tj = add_and_get_var(target)
    i = solver.model().eval(ti)
    j = solver.model().eval(tj)
    return f"{i},{j}"


def p1(solver: Solver) -> str:
    return find("SHOVEL", solver)


def p2(solver: Solver) -> str:
    return find("X", solver)


if __name__ == "__main__":
    data = read_file("2026/samples/07.in")
    data = read_file("2026/ins/07.in")

    solver = create_solver(data)
    if solver.check() != z3.sat:
        raise ValueError("Solver not sat")

    print(f"part 1: {p1(solver)}")
    print(f"part 2: {p2(solver)}")
