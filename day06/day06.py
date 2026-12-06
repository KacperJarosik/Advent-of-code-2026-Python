import math
from pathlib import Path


def read_input(file_path: str | Path = "input.txt") -> dict[int, set[int]]:
    result: dict[int, set[int]] = {}
    path = Path(file_path)

    with path.open(encoding="utf-8") as file:
        for line in file:
            cleaned = line.strip()
            if not cleaned:
                continue

            left_part, right_part = cleaned.split("-", maxsplit=1)
            left_num = int(left_part.strip())
            right_nums = [int(item.strip()) for item in right_part.split(",") if item.strip()]

            # 1. The key on the left side receives a set of numbers from the right side
            result.setdefault(left_num, set()).update(right_nums)

            
            # 2. Each number on the right-hand side becomes a key with a set containing the number on the left-hand side
            for right_num in right_nums:
                result.setdefault(right_num, set()).add(left_num)

    return result



def part1() -> int:
    connections = read_input("input.txt")

    while len(connections) > 1:
        min_connections = min(len(v) for v in connections.values())
        to_remove = [k for k, v in connections.items() if len(v) == min_connections]

        for key in to_remove:
            connections.pop(key)
            for v in connections.values():
                v.difference_update(to_remove)

    return sum(connections.keys())


def part2(target_id: int = 2026) -> str:
    conns = read_input("input.txt")
    dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
    coords: dict[int, tuple[int, int]] = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    occ: dict[tuple[int, int], int] = {xy: k for k, xy in coords.items()}

    def valid(node: int, x: int, y: int) -> bool:
        if x < 0 or y < 0 or (x, y) in occ:
            return False

        nbrs = conns[node]
        # Placed neighbors must be adjacent; occupied adjacent cells must be neighbors
        return all(
            abs(coords[n][0] - x) + abs(coords[n][1] - y) == 1
            for n in nbrs
            if n in coords
        ) and all(
            (adj := occ.get((x + dx, y + dy))) is None or adj in nbrs
            for dx, dy in dirs
        )

    def solve() -> tuple[int, int] | None:
        stack: list[tuple[int, list[tuple[int, int]]]] = []

        while target_id not in coords:
            cands = [
                (
                    nbr,
                    [
                        (px + dx, py + dy)
                        for dx, dy in dirs
                        if valid(nbr, px + dx, py + dy)
                    ],
                )
                for node, (px, py) in coords.items()
                for nbr in conns[node]
                if nbr not in coords
            ]

            if cands:
                node, cells = min(cands, key=lambda x: len(x[1]))
                stack.append((node, list(reversed(cells))))

            # Resume the previous choice when a branch has no valid placement.
            while stack:
                node, cells = stack[-1]

                if node in coords:
                    del occ[coords.pop(node)]

                if cells:
                    xy = cells.pop()
                    coords[node], occ[xy] = xy, node
                    break

                stack.pop()
            else:
                return None

        return coords[target_id]

    res = solve()
    return f"{res[0]},{res[1]}"

if __name__ == "__main__":
    print(f"Result part1: {part1()}")
    print(f"Result part2: {part2()}")