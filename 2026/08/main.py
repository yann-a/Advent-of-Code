from aoc import AOC
from math import isqrt

aoc = AOC(8,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(0).strip().split('\n')

def part1():
    seed = input[0].split()[-1]
    start = int(input[1].split()[-1])
    length = int(input[2].split()[-1])

    step = 1
    while len(seed) < start + length:
        seed += seed[step - 1:2 * step - 1][::-1]
        step += 1

    return seed[start - 1:start - 1 + length]

def part2():
    seed = input[0].split()[-1]
    start = int(input[1].split()[-1]) + 100000000000000 - 1
    length = int(input[2].split()[-1])

    password = ''
    for i in range(start, start + length):
        while i >= len(seed):
            k = (isqrt(8 * (i - len(seed)) + 1) - 1) // 2

            l = k * (k + 1) // 2 # Start of the block where the letter was added

            offset = i - l - len(seed)
            i = 2 * k - offset

        password += seed[i]

    return password

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
