import os

name = os.listdir("/input")[0]
tokens = iter(open("/input/" + name).read().split())
answers = []
for _ in range(int(next(tokens))):
    rows = int(next(tokens))
    cols = int(next(tokens))
    width = cols + 1
    grid = "#" * width + "#".join(next(tokens) for _ in range(rows)) + "#" * width
    frontier = {grid.index("S")}
    visited = set(frontier)
    end = grid.index("E")
    distance = 0
    while frontier and end not in frontier:
        frontier = {
            nxt
            for cell in frontier
            for nxt in (cell - 1, cell + 1, cell - width, cell + width)
            if grid[nxt] != "#" and nxt not in visited
        }
        visited |= frontier
        distance += 1
    answers.append(str(distance if end in frontier else -1))
os.makedirs("/output", exist_ok=True)
open("/output/" + name[:-3] + ".out", "w").write("\n".join(answers) + "\n")
