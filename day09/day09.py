DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
PIPES = {"|": (0, 1), "-": (2, 3), "F": (1, 3),
         "7": (1, 2), "L": (0, 3), "J": (0, 2)}
BASE_COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def read_input(filename: str = "input.txt") -> list[list[str]]:
    try:
        with open(filename, "r") as f:
            return [list(line) for line in f.read().splitlines()]
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Ensure the file exists.")
        raise


def connection(grid: list[list[str]], r: int, c: int, direction: int) -> str:
    dr, dc = DIRECTIONS[direction]
    r, c = r + dr, c + dc
    if not (0 <= r < len(grid) and 0 <= c < len(grid[0])) or grid[r][c] == "#":
        return "N"
    if grid[r][c] == ".":
        return "?"
    return "Y" if direction ^ 1 in PIPES[grid[r][c]] else "N"


def part1() -> int:
    grid = read_input()
    rows, cols = len(grid), len(grid[0])

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue
                connections = [connection(grid, r, c, d) for d in range(4)]
                for pipe, directions in PIPES.items():
                    if all(connections[d] == "Y" for d in directions) or all(
                        connections[d] == "N" for d in range(4) if d not in directions
                    ):
                        grid[r][c] = pipe
                        changed = True

    return sum(
        BASE_COSTS[cell] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell in BASE_COSTS
    )


def part2() -> int:
    grid = read_input()
    rows, cols = len(grid), len(grid[0])
    number_traces = sum(cell != "#" for row in grid for cell in row)

    def incomplete_loop(r: int, c: int, start: int, end: int) -> bool:
        dr, dc = DIRECTIONS[start]
        current_r, current_c = r + dr, c + dc
        dr, dc = DIRECTIONS[end]
        target = (r + dr, c + dc)
        direction, number_cells = start, 2

        while (current_r, current_c) != target and number_cells < number_traces:
            cell = grid[current_r][current_c]
            if cell == ".":
                return False
            direction = next(d for d in PIPES[cell] if d != direction ^ 1)
            dr, dc = DIRECTIONS[direction]
            current_r, current_c = current_r + dr, current_c + dc
            number_cells += 1

        return (current_r, current_c) == target and number_cells < number_traces

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue
                connections = [connection(grid, r, c, d) for d in range(4)]
                for start in range(4):
                    if connections[start] == "Y":
                        for end in range(4):
                            if end != start and incomplete_loop(r, c, start, end):
                                connections[end] = "N"

                for pipe, directions in PIPES.items():
                    if all(connections[d] == "Y" for d in directions) or all(
                        connections[d] == "N" for d in range(4) if d not in directions
                    ):
                        grid[r][c] = pipe
                        changed = True

    return sum(
        BASE_COSTS[cell] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell in BASE_COSTS
    )


if __name__ == "__main__":
    print(f"Result part1: {part1()}")
    print(f"Result part2: {part2()}")
