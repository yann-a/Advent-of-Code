from aoc import AOC
from collections import namedtuple
from itertools import chain
from queue import PriorityQueue

aoc = AOC(12,  2026, __file__)

input = aoc.input.strip().split('\n\n\n')
#input = aoc.get_example(0).strip().split('\n\n\n')

DIR4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]
NB_EXP = 8

Template = namedtuple('Template', 'recursive grid dists')

def part1():
    SIDE = None

    templates = {}
    for room in input:
        name, recursive, grid = room.split('\n\n')
        name = name[6:-2]
        recursive = recursive.split('\n')
        grid = grid.split('\n')

        if SIDE is None:
            SIDE = len(recursive)

        openings = [None] * 4
        for x in range(SIDE):
            if grid[0][x] == '.': openings[0] = (0, x)
            if grid[-1][x] == '.': openings[2] = (SIDE - 1, x)
        for y in range(SIDE):
            if grid[y][0] == '.': openings[3] = (y, 0)
            if grid[y][-1] == '.': openings[1] = (y, SIDE - 1)

        dists = {}
        for i, (oy, ox) in enumerate(openings):
            seen = set()
            edge = {(oy, ox)}
            t = 0
            while edge:
                new_edge = set()
                for y, x in edge:
                    seen.add((y, x))
                    if (y, x) != (oy, ox) and (y, x) in openings:
                        dists[(i, openings.index((y, x)))] = t + 1
                    for dy, dx in DIR4:
                        if 0 <= y + dy < SIDE and 0 <= x + dx < SIDE and (y + dy, x + dx) not in seen and grid[y + dy][x + dx] == '.':
                            new_edge.add((y + dy, x + dx))
                edge = new_edge
                t += 1

        templates[name] = Template(recursive, grid, [dists])

    for i in range(NB_EXP + 1):
        ndists = {}
        for name in templates:
            dists = {}

            for oy, ox, od in chain(
                ((y, 0, 3) for y in range(SIDE)),
                ((y, SIDE - 1, 1) for y in range(SIDE)),
                ((0, x, 0) for x in range(SIDE)),
                ((SIDE - 1, x, 2) for x in range(SIDE))
            ):
                seen = set()
                q = PriorityQueue()
                q.put((0, oy, ox, od)) # length, y, x, URDL
                while not q.empty():
                    l, y, x, d = q.get()
                    if (y, x, d) in seen:
                        continue
                    seen.add((y, x, d))

                    if y == -1 and od != 0:
                        dists[(od, 0)] = l
                        continue
                    elif x == SIDE and od != 1:
                        dists[(od, 1)] = l
                        continue
                    elif y == SIDE and od != 2:
                        dists[(od, 2)] = l
                        continue
                    elif x == -1 and od != 3:
                        dists[(od, 3)] = l
                        continue
                    
                    for nd in range(4):
                        if (d, nd) in templates[templates[name].recursive[y][x]].dists[-1]:
                            ny, nx = y + DIR4[nd][0], x + DIR4[nd][1]
                            nnd = (nd + 2) % 4
                            if (ny, nx, nnd) not in seen:
                                q.put((l + templates[templates[name].recursive[y][x]].dists[-1][(d, nd)], ny, nx, nnd))

            ndists[name] = dists

        for name in ndists:
            templates[name].dists.append(ndists[name])

    return templates['T'].dists[-1][(3, 1)] - 1

p1_sol = part1()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
