"""tiny-maze entry: BFS shortest path length from S to E for each maze.

Reads the first file in /input (T test cases: "R C" then R grid rows,
'S' start, 'E' end, '#' wall) and writes one distance per line
(-1 if unreachable) to the output directory, which can be overridden
with the MAKEFUN_OUTPUT_DIR environment variable (default /output).
"""

import os
from collections import deque

INPUT_DIR = "/input"
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def shortest_path(grid, start, end):
    """BFS shortest step count from start to end, or -1 if unreachable."""
    rows, cols = len(grid), len(grid[0])
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            return dist[(r, c)]
        for nr, nc in (r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return -1


def solve(lines):
    """Parse all test cases from input lines and return a list of distances."""
    t = int(lines[0])
    i = 1
    results = []
    for _ in range(t):
        r_count, c_count = map(int, lines[i].split())
        i += 1
        grid = lines[i:i + r_count]
        i += r_count
        start = end = None
        for r in range(r_count):
            for c in range(c_count):
                if grid[r][c] == "S":
                    start = (r, c)
                if grid[r][c] == "E":
                    end = (r, c)
        results.append(shortest_path(grid, start, end))
    return results


def main():
    name = os.listdir(INPUT_DIR)[0]
    with open(os.path.join(INPUT_DIR, name)) as fh:
        lines = fh.read().split("\n")
    results = solve(lines)
    out_name = os.path.basename(name)[:-2] + "out"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as fh:
        fh.write("\n".join(map(str, results)))


if __name__ == "__main__":
    main()
