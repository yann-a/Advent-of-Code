from aoc import AOC

aoc = AOC(2,  2026, __file__)

input = aoc.input.strip().split('\n')[0]
#input = 'roygbvroygbvroygbv'

PATH = 'roygbv'

def part1():
    p = 0
    for c in input:
        if PATH.index(c) > (p % len(PATH)):
            p += PATH.index(c) - (p % len(PATH))
        else:
            p += len(PATH) - (p % len(PATH)) + PATH.index(c)

    return p

def part2():
    _input = ''.join(sorted(list(input), key=lambda c: (-PATH.index(c)) % len(PATH)))

    p = 0
    for c in _input:
        if PATH.index(c) > (p % len(PATH)):
            p += PATH.index(c) - (p % len(PATH))
        else:
            p += len(PATH) - (p % len(PATH)) + PATH.index(c)

    return p

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
