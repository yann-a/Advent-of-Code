from aoc import AOC

aoc = AOC(1,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(0).strip().split('\n')

def part1():
    ids = list(map(int, input))
    r = [(i, ids.count(i)) for i in set(ids)]
    r.sort(key=lambda t: -t[1])

    return r[0][0] * r[1][0] * r[2][0]

def part2():
    ids = list(map(int, input))
    r = [(i, ids.count(i)) for i in set(ids)]
    r.sort(key=lambda t: -t[1])

    return r[-1][0] * r[-2][0] * r[-3][0]

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
