from glob import glob
from pathlib import Path


CELL_TYPES = bytes(35 if value == 35 else 0 for value in range(256))


def solve(lines):
    if not lines:
        return -1
    width = max(map(len, lines)) + 2
    grid = bytearray(b"#" * (width * (len(lines) + 2)))
    for row, line in enumerate(lines, 1):
        offset = row * width + 1
        grid[offset:offset + len(line)] = line.encode("ascii", "replace")
    start = grid.rfind(b"S")
    end = grid.rfind(b"E")
    if start < 0 or end < 0:
        return -1

    grid = grid.translate(CELL_TYPES)
    grid[start] = 1
    grid[end] = 2
    forward = [start]
    backward = [end]
    distance = 0
    while forward and backward:
        if len(forward) <= len(backward):
            frontier = forward
            mark, other = 1, 2
        else:
            frontier = backward
            mark, other = 2, 1
        next_frontier = []
        distance += 1
        for cell in frontier:
            for neighbor in (cell - width, cell + width, cell - 1, cell + 1):
                state = grid[neighbor]
                if state == other:
                    return distance
                if state == 0:
                    grid[neighbor] = mark
                    next_frontier.append(neighbor)
        if mark == 1:
            forward = next_frontier
        else:
            backward = next_frontier
    return -1


def main():
    inputs = sorted(glob("/input/*.in"))
    if not inputs:
        return
    source = Path(inputs[0])
    mazes = []
    maze = []
    with source.open() as stream:
        for line in stream:
            line = line.rstrip("\r\n")
            if not line:
                if maze:
                    mazes.append(maze)
                    maze = []
            else:
                maze.append(line)
        if maze:
            mazes.append(maze)
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / (source.stem + ".out")).write_text(
        "".join(f"{solve(maze)}\n" for maze in mazes)
    )


if __name__ == "__main__":
    main()
