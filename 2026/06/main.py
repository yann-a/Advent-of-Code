from aoc import AOC
from collections import defaultdict
from math import sqrt

aoc = AOC(6,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(0).strip().split('\n')

def part1():
    g = defaultdict(set)
    for line in input:
        s, ts = line.split('-')
        ts = ts.split(',')

        for t in ts:
            g[s].add(t)
            g[t].add(s)

    corners = []
    for n in g:
        if len(g[n]) == 2:
            corners.append(n)

    centers = []
    for s in corners:
        path = set([s])
        centers.append(set())
        while True:
            c1, c2 = list(g[s] - path)
            s = list((g[c1] & g[c2]) - path)[0]

            if s in corners:
                break

            centers[-1].add(s)
            path.add(c1)
            path.add(c2)
            path.add(s)

    return list(centers[0] & centers[1] & centers[2] & centers[3])[0]

def part2():
    g = defaultdict(set)
    for line in input:
        s, ts = line.split('-')
        ts = ts.split(',')

        for t in ts:
            g[s].add(t)
            g[t].add(s)

    corners = []
    for n in g:
        if len(g[n]) == 2:
            corners.append(n)

    side = int(sqrt(len(g)))
    grid = [[None for _ in range(side)] for _ in range(side)]
    grid[0][0] = list(corners)[0]
    placed = set([grid[0][0]])

    for y in range(1, side):
        candidates = g[grid[y - 1][0]]
        a, b = sorted(list(candidates - placed), key=lambda n: len(g[n]))
        grid[y][0] = a
        placed.add(a)

    for x in range(1, side):
        for y in range(side):
            grid[y][x] = list(g[grid[y][x - 1]] - placed)[0]
            placed.add(grid[y][x])

    grid_coordinates = {}
    real_coordinates = {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35)
    }
    for y in range(side):
        for x in range(side):
            if int(grid[y][x]) <= 3 or grid[y][x] == '2026':
                grid_coordinates[grid[y][x]] = (y, x)

    factor = sqrt((real_coordinates['1'][0] - real_coordinates['2'][0]) ** 2 + (real_coordinates['1'][1] - real_coordinates['2'][1]) ** 2) / \
        sqrt((grid_coordinates['1'][0] - grid_coordinates['2'][0]) ** 2 + (grid_coordinates['1'][1] - grid_coordinates['2'][1]) ** 2)

    grid_dists = {
        p: sqrt((grid_coordinates[p][0] - grid_coordinates['2026'][0]) ** 2 + (grid_coordinates[p][1] - grid_coordinates['2026'][1]) ** 2) for p in '123'
    }
    real_dists = {
        p: grid_dists[p] * factor for p in '123'
    }

    # Trilateration
    a = 2 * (real_coordinates['1'][1] - real_coordinates['2'][1])
    b = 2 * (real_coordinates['1'][0] - real_coordinates['2'][0])
    c = (real_coordinates['1'][1] ** 2 + real_coordinates['1'][0] ** 2 - real_dists['1'] ** 2) - (real_coordinates['2'][1] ** 2 + real_coordinates['2'][0] ** 2 - real_dists['2'] ** 2)
    e = 2 * (real_coordinates['1'][1] - real_coordinates['3'][1])
    f = 2 * (real_coordinates['1'][0] - real_coordinates['3'][0])
    g = (real_coordinates['1'][1] ** 2 + real_coordinates['1'][0] ** 2 - real_dists['1'] ** 2) - (real_coordinates['3'][1] ** 2 + real_coordinates['3'][0] ** 2 - real_dists['3'] ** 2)
        
    y = (c * f - b * g) / (a * f - b * e)
    x = (a * g - c * e) / (a * f - b * e)

    return f'{int(x)},{int(y)}'

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
