from aoc import AOC
import sys, copy

aoc = AOC(9,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(6).strip().split('\n')

CHARS = {
    '#': (set(), 0),
    '.': (set([(-1, 0), (0, 1), (1, 0), (0, -1)]), 0),
    '|': (set([(1, 0), (-1, 0)]), 2),
    '-': (set([(0, 1), (0, -1)]), 3),
    'F': (set([(1, 0), (0, 1)]), 5),
    '7': (set([(1, 0), (0, -1)]), 7),
    'L': (set([(-1, 0), (0, 1)]), 11),
    'J': (set([(-1, 0), (0, -1)]), 13)
}

def part1():
    h, w = len(input), len(input[0])
    poss = [[CHARS[input[y][x]][0] for x in range(w)] for y in range(h)]

    old = None
    while old != poss:
        old = copy.deepcopy(poss)

        for y in range(h):
            for x in range(w):
                if len(poss[y][x]) <= 2:
                    continue

                poss[y][x] = {(dy, dx) for dy, dx in poss[y][x] if 0 <= y + dy < h and 0 <= x + dx < w and (-dy, -dx) in poss[y + dy][x + dx]}
                fixed_neighbours = {(dy, dx) for dy, dx in poss[y][x] if 0 <= y + dy < h and 0 <= x + dx < w and len(poss[y + dy][x + dx]) == 2}
                if len(fixed_neighbours) == 2:
                    poss[y][x] = fixed_neighbours

    return sum(CHARS[t][1] * (1 + y + 1000 * x) for y in range(h) for x in range(w) for t in CHARS if CHARS[t][0] == poss[y][x])

def part2():
    h, w = len(input), len(input[0])
    poss = [[CHARS[input[y][x]][0] for x in range(w)] for y in range(h)]

    old = None
    while old != poss:
        old = copy.deepcopy(poss)

        for y in range(h):
            for x in range(w):
                if len(poss[y][x]) <= 2:
                    continue

                poss_neighbours = {(dy, dx) for dy, dx in poss[y][x] if 0 <= y + dy < h and 0 <= x + dx < w and (-dy, -dx) in poss[y + dy][x + dx]}
                fixed_neighbours = {(dy, dx) for dy, dx in poss_neighbours if len(poss[y + dy][x + dx]) == 2}
                
                if len(fixed_neighbours) == 2:
                    poss_neighbours = fixed_neighbours
                elif len(fixed_neighbours) == 1 and len(poss_neighbours) > 2:
                    dy, dx = list(fixed_neighbours)[0]
                    n, o = (y + dy, x + dx), (y, x)
                    while len(poss[n[0]][n[1]]) == 2:
                        dy, dx = list({(dy, dx) for dy, dx in poss[n[0]][n[1]] if not (n[0] + dy == o[0] and n[1] + dx == o[1])})[0]
                        n, o = (n[0] + dy, n[1] + dx), n
                    poss_neighbours = {(dy, dx) for dy, dx in poss_neighbours if not (y + dy == n[0] and x + dx == n[1])}

                poss[y][x] = poss_neighbours

    return sum(CHARS[t][1] * (1 + y + 1000 * x) for y in range(h) for x in range(w) for t in CHARS if CHARS[t][0] == poss[y][x])

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
