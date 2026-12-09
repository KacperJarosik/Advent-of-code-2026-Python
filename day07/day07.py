import re
from collections import deque


def part1() -> tuple[int, int]:
    def read_input(filename: str = "input.txt") -> dict[str, tuple[str, str]]:
        instructions: dict[str, tuple[str, str]] = {}
        try:
            with open(filename, "r") as f:
                for line in f.read().splitlines():
                    if not line.strip():
                        continue
                    parts = line.split()
                    name = parts[0]

                    if parts[2] == "at":
                        x, y = parts[3].split(",")
                        instructions[name] = (x, y)
                    elif parts[2] == "between":
                        p1, p2 = parts[3], parts[5]
                        instructions[name] = (
                            f"({p1}[0]+{p2}[0])//2",
                            f"({p1}[1]+{p2}[1])//2",
                        )
                    else:
                        dx, dy = parts[2].split(",")
                        ref = parts[4]
                        instructions[name] = (f"{ref}[0]{dx}", f"{ref}[1]{dy}")

            return instructions
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found. Ensure the file exists.")
            raise

    instructions = deque(read_input().items())
    data: dict[str, tuple[int, int]] = {}

    while instructions:
        name, (expr_x, expr_y) = instructions.popleft()
        try:
            x = eval(expr_x, {}, data)
            y = eval(expr_y, {}, data)
            data[name] = (x, y)

            if name == "SHOVEL":
                return data["SHOVEL"]
        except NameError:
            instructions.append((name, (expr_x, expr_y)))

    return (0, 0)


def part2(filename: str = "input.txt") -> tuple[int, int]:
    equations: list[tuple[dict[str, float], float, float]] = []
    adj: dict[str, set[str]] = {}

    with open(filename, "r") as f:
        for line in f.read().splitlines():
            if not line.strip():
                continue
            parts = line.split()
            name = parts[0]

            if parts[2] == "at":
                x, y = map(float, parts[3].split(","))
                coeffs = {name: 1.0}
            elif parts[2] == "between":
                p1, p2 = parts[3], parts[5]
                coeffs = {name: 2.0, p1: -1.0, p2: -1.0}
                x, y = 0.0, 0.0
            else:
                dx, dy = map(float, parts[2].split(","))
                ref = parts[4]
                coeffs = {name: 1.0, ref: -1.0}
                x, y = dx, dy

            equations.append((coeffs, x, y))
            for u in coeffs:
                adj.setdefault(u, set()).update(coeffs.keys())

    # 1. Wybierz tylko punkty połączone z "X"
    comp: set[str] = set()
    queue = deque(["X"])
    while queue:
        u = queue.popleft()
        if u in comp:
            continue
        comp.add(u)
        for v in adj.get(u, ()):
            if v not in comp:
                queue.append(v)

    vars_list = sorted(comp)
    var_idx = {v: i for i, v in enumerate(vars_list)}
    n = len(vars_list)

    # 2. Zbuduj macierz [A | rhs_x | rhs_y]
    M: list[list[float]] = []
    for coeffs, rx, ry in equations:
        if all(u in var_idx for u in coeffs):
            row = [0.0] * (n + 2)
            for u, c in coeffs.items():
                row[var_idx[u]] = c
            row[n] = rx
            row[n + 1] = ry
            M.append(row)

    # 3. Eliminacja Gaussa-Jordana
    pivot_row = 0
    col_to_row: dict[int, int] = {}
    for col in range(n):
        pivot = next((r for r in range(pivot_row, len(M)) if abs(M[r][col]) > 1e-9), None)
        if pivot is None:
            continue

        M[pivot_row], M[pivot] = M[pivot], M[pivot_row]
        div = M[pivot_row][col]
        M[pivot_row] = [val / div for val in M[pivot_row]]

        for r in range(len(M)):
            if r != pivot_row and abs(M[r][col]) > 1e-9:
                factor = M[r][col]
                M[r] = [M[r][c] - factor * M[pivot_row][c] for c in range(n + 2)]

        col_to_row[col] = pivot_row
        pivot_row += 1

    r = col_to_row[var_idx["X"]]
    return round(M[r][n]), round(M[r][n + 1])

if __name__ == "__main__":
    print(f"Result part1: {part1()[0]},{part1()[1]}")
    print(f"Result part2: {part2()[0]},{part2()[1]}")