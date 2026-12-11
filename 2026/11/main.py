from aoc import AOC

aoc = AOC(11,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(0).strip().split('\n')

def part1():
    vars = {'acc': 2026}
    for line in input:
        if 'if' in line:
            line += ' else acc'
        exec(line, vars)
    return vars['acc']

def part2():
    ranges = [(2026, 2026)]
    for line in input[::-1]:
        _, line = line.split(' = ')
        inst = line.split(' if ')[0]

        op1, op, op2 = inst.split()
        min_v, max_v = float('-inf'), float('inf')
        if 'if' in line and '<' in line: max_v = int(line.split()[-1]) - 1
        elif 'if' in line and '>' in line: min_v = int(line.split()[-1]) + 1

        nranges = []
        for a, b in ranges:
            if op == '+':
                val = int(op1) if op2 == 'acc' else int(op2)
                nranges.append((max(a - val, min_v), min(b - val, max_v)))
            elif op == '-' and op1 == 'acc':
                val = int(op2)
                nranges.append((max(a + val, min_v), min(b + val, max_v)))
            else:
                val = int(op1)
                nranges.append((max(val - b, min_v), min(val - a, max_v)))

        for a, b in ranges:
            if b > max_v:
                nranges.append((max(max_v + 1, a), b))
            if a < min_v:
                nranges.append((a, min(min_v - 1, b)))

        nranges = [(a, b) for a, b in nranges if a <= b]

        ranges = []
        nranges.sort()
        curr_s, curr_e = nranges[0]
        for a, b in nranges[1:]:
            if a <= curr_e + 1:
                curr_e = max(curr_e, b)
            else:
                ranges.append((curr_s, curr_e))
                curr_s, curr_e = a, b
        ranges.append((curr_s, curr_e))

    return sum(b - a + 1 for a, b in ranges)

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
