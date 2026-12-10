"""64-Maze Blitz: fastest Python solver (make.fun).

Reads a batch of mazes from /input/<id>.in (or the directory named by
MAKEFUN_INPUT_DIR) and writes the fewest steps from S to E for each
maze to /output/<id>.out (or MAKEFUN_OUTPUT_DIR). Breadth-first
search, layer by layer, over a flat grid padded with walls, so no
bounds check and no row wrap are ever needed.
"""

import os

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def solve_maze(rows, r, c):
    w = c + 2
    size = (r + 2) * w
    grid = bytearray(b"#" * size)
    s = -1
    e = -1
    for i, row in enumerate(rows):
        base = (i + 1) * w + 1
        grid[base:base + c] = row
        j = row.find(b"S")
        if j >= 0:
            s = base + j
        j = row.find(b"E")
        if j >= 0:
            e = base + j
    visited = bytearray(size)
    visited[s] = 1
    frontier = [s]
    head = 0
    dist = 0
    # The four neighbours are checked inline, not through a tuple built
    # per popped cell: on the 250k-cell stress case that allocation was
    # the largest per-cell overhead left in the loop.
    while head < len(frontier):
        dist += 1
        level_end = len(frontier)
        while head < level_end:
            u = frontier[head]
            head += 1
            v = u - w
            if not visited[v] and grid[v] != WALL:
                if v == e:
                    return dist
                visited[v] = 1
                frontier.append(v)
            v = u + w
            if not visited[v] and grid[v] != WALL:
                if v == e:
                    return dist
                visited[v] = 1
                frontier.append(v)
            v = u - 1
            if not visited[v] and grid[v] != WALL:
                if v == e:
                    return dist
                visited[v] = 1
                frontier.append(v)
            v = u + 1
            if not visited[v] and grid[v] != WALL:
                if v == e:
                    return dist
                visited[v] = 1
                frontier.append(v)
    return -1


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    pos = 1
    answers = []
    for _ in range(t):
        r, c = lines[pos].split()
        r = int(r)
        c = int(c)
        pos += 1
        answers.append(str(solve_maze(lines[pos:pos + r], r, c)))
        pos += r
    return "\n".join(answers) + ("\n" if t else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if not names:
        raise SystemExit(f"no .in file in {in_dir}")
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    out = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as f:
        f.write(out)


if __name__ == "__main__":
    main()
