from aoc import AOC

aoc = AOC(3,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(13).strip().split('\n')

def part1():
    h, w = len(input), len(input[0])
    s = 0

    for y in range(h):
        for x in range(w):
            if input[y][x] != '#':
                continue

            for side in range(1, min(h - y, w - x)):
                s += input[y + side][x] == '#' and input[y][x + side] == '#' and input[y + side][x + side] == '#'

    return s

def part2():
    h, w = len(input), len(input[0])
    s = 0

    for y in range(h):
        for x in range(w):
            if input[y][x] != '#':
                continue

            # If the second point is at (y + dy, x + dx) and is to the right and down from the first,
            # the leftmost point is at x' = x - dy, the rightmost point is at x' = x + dx and the
            # lowest one is at y' = y + dy + dx. So we need x + dx < w, x - dy >= 0, y + dy + dx < h
            for dy in range(x + 1):
                for dx in range(1, min(w - x, h - (y + dy))):
                    points = [(y + dy, x + dx), (y + dy + dx, x + dx - dy), (y + dx, x - dy)]

                    if all(input[ty][tx] == '#' for ty, tx in points):
                        s += 1

    return s

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
