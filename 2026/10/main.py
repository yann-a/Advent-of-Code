from aoc import AOC
from heapdict import heapdict
from collections import defaultdict

aoc = AOC(10,  2026, __file__)

input = aoc.input.strip().split('\n\n')
#input = aoc.get_example(0).strip().split('\n\n')

DIR4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def dists_to_safe(grid, dists, safe):
    edge = {safe}

    while len(edge) > 0:
        new_edge = set()
        for y, x in edge:
            for dy, dx in DIR4:
                if (y + dy, x + dx) not in dists and grid[y + dy][x + dx] != '#':
                    dists[(y + dy, x + dx)] = dists[(y, x)] + 1
                    new_edge.add((y + dy, x + dx))
        edge = new_edge

def part1():
    s = 1
    for grid in input:
        grid = grid.split('\n')
        h, w = len(grid), len(grid[0])

        dists = {}
        safe_spots = []
        robots = []
        for y in range(h):
            for x in range(w):
                if grid[y][x] == 'S':
                    safe_spots.append((y, x))
                    dists[(y, x)] = 0
                    dists_to_safe(grid, dists, (y, x))
                elif grid[y][x] == '@':
                    robots.append((y, x))

        s *= sum(dists[robot] for robot in robots)

    return s

def move(grid, robots, dy, dx):
    nrobots = []
    for robot in robots:
        y, x = robot
        if grid[y + dy][x + dx] == '#':
            nrobots.append((y, x))
        else:
            nrobots.append((y + dy, x + dx))
    return tuple(nrobots)

def astar(grid, dists, robots):
    heuristic = lambda robots: max(dists[robot] for robot in robots)
    
    g = defaultdict(lambda: float('inf'))
    g[robots] = 0

    openlist = heapdict()
    openlist[robots] = heuristic(robots)

    while openlist:
        robots, _ = openlist.popitem()

        if all(grid[y][x] == 'S' for y, x in robots):
            return g[robots]

        for dy, dx in DIR4:
            nrobots = move(grid, robots, dy, dx)
            tentative_g = g[robots] + 1
            if tentative_g < g[nrobots]:
                g[nrobots] = tentative_g
                openlist[nrobots] = tentative_g + heuristic(nrobots)

def part2():
    s = 1
    for grid in input:
        grid = grid.split('\n')
        h, w = len(grid), len(grid[0])

        dists = {}
        safe_spots = []
        robots = []
        for y in range(h):
            for x in range(w):
                if grid[y][x] == 'S':
                    safe_spots.append((y, x))
                    dists[(y, x)] = 0
                    dists_to_safe(grid, dists, (y, x))
                elif grid[y][x] == '@':
                    robots.append((y, x))

        s *= astar(grid, dists, tuple(robots))

    return s

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
