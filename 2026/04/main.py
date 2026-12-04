from aoc import AOC

aoc = AOC(4,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(0).strip().split('\n')

def part1():
    s = 0
    for line in input:
        for l in range(1, len(line) + 1):
            corr = {}
            for i, c in enumerate(line):
                if c == '?':
                    continue
                if i % l not in corr:
                    corr[i % l] = c
                elif corr[i % l] == c:
                    pass
                else:
                    break
            else:
                s += l
                break

    return s

def part2():
    line = ''.join(input)
    for l in range(1, len(line) + 1):
        corr = {}
        for i, c in enumerate(line):
            if c == '?':
                continue
            if i % l not in corr:
                corr[i % l] = c
            elif corr[i % l] == c:
                pass
            else:
                break
        else:
            return l

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
