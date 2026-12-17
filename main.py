import os
import sys

WALL = 35  # '#'


def solve_maze(rows):
    h = len(rows)
    w = 0
    for r in rows:
        if len(r) > w:
            w = len(r)
    if h == 0 or w == 0:
        return -1
    wp = w + 2
    grid = bytearray(b"#" * ((h + 2) * wp))
    start = -1
    end = -1
    for i, r in enumerate(rows):
        off = (i + 1) * wp + 1
        grid[off:off + len(r)] = r
        if start < 0:
            j = r.find(b"S")
            if j >= 0:
                start = off + j
        if end < 0:
            j = r.find(b"E")
            if j >= 0:
                end = off + j
    if start < 0 or end < 0:
        return -1
    if start == end:
        return 0
    n = len(grid)
    dist_a = [-1] * n
    dist_b = [-1] * n
    dist_a[start] = 0
    dist_b[end] = 0
    front_a = [start]
    front_b = [end]
    depth_a = 0
    depth_b = 0
    g = grid
    da = dist_a
    db = dist_b
    wall = WALL
    while front_a and front_b:
        # Expand the smaller frontier one level. Neighbors are unrolled
        # and all hot names are locals to keep the per-cell cost low.
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                nb = cell - wp
                if g[nb] != wall and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        return depth_a + other
                    da[nb] = depth_a
                    append(nb)
                nb = cell + wp
                if g[nb] != wall and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        return depth_a + other
                    da[nb] = depth_a
                    append(nb)
                nb = cell - 1
                if g[nb] != wall and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        return depth_a + other
                    da[nb] = depth_a
                    append(nb)
                nb = cell + 1
                if g[nb] != wall and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        return depth_a + other
                    da[nb] = depth_a
                    append(nb)
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                nb = cell - wp
                if g[nb] != wall and db[nb] < 0:
                    other = da[nb]
                    if other >= 0:
                        return depth_b + other
                    db[nb] = depth_b
                    append(nb)
                nb = cell + wp
                if g[nb] != wall and db[nb] < 0:
                    other = da[nb]
                    if other >= 0:
                        return depth_b + other
                    db[nb] = depth_b
                    append(nb)
                nb = cell - 1
                if g[nb] != wall and db[nb] < 0:
                    other = da[nb]
                    if other >= 0:
                        return depth_b + other
                    db[nb] = depth_b
                    append(nb)
                nb = cell + 1
                if g[nb] != wall and db[nb] < 0:
                    other = da[nb]
                    if other >= 0:
                        return depth_b + other
                    db[nb] = depth_b
                    append(nb)
            front_b = nxt
    return -1


def solve(data):
    if b"\r" in data:
        data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    data = data.strip(b"\n")
    if not data:
        return ""
    answers = []
    for block in data.split(b"\n\n"):
        if not block.strip(b"\n"):
            continue
        rows = [r for r in block.split(b"\n") if r]
        if rows:
            answers.append(str(solve_maze(rows)))
    if not answers:
        return ""
    return "\n".join(answers) + "\n"


def main():
    argv = sys.argv
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    elif len(argv) == 2:
        in_path = argv[1]
        stem = os.path.splitext(os.path.basename(in_path))[0]
        out_path = os.path.join("/output", stem + ".out")
    else:
        names = [name for name in os.listdir("/input")
                 if os.path.isfile(os.path.join("/input", name))]
        names.sort()
        name = names[0]
        in_path = os.path.join("/input", name)
        stem = os.path.splitext(name)[0]
        out_path = os.path.join("/output", stem + ".out")
    with open(in_path, "rb") as f:
        data = f.read()
    result = solve(data)
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
