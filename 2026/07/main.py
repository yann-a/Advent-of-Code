from aoc import AOC
from functools import cache
import z3

aoc = AOC(7,  2026, __file__)

input = aoc.input.strip().split('\n')
#input = aoc.get_example(0).strip().split('\n')

insts = {}

@cache
def get_loc(element):
    inst = insts[element]
    if inst.startswith('at '):
        return map(int, inst[3:].split(','))
    elif 'from' in inst:
        coords, from_ref = inst.split(' from ')
        dx, dy = map(int, coords.split(','))
        rx, ry = get_loc(from_ref)
        return rx + dx, ry + dy
    else:
        r1, r2 = inst[8:].split(' and ')
        x1, y1 = get_loc(r1)
        x2, y2 = get_loc(r2)
        return (x1 + x2) // 2, (y1 + y2) // 2

def part1():
    for line in input:
        element, location = line.split(' is ')
        insts[element] = location

    x, y = get_loc('SHOVEL')
    return f'{x},{y}'

class defaultnodedict(dict):
    def __missing__(self, key):
        ret = self[key] = (z3.Real(f'{key}x'), z3.Real(f'{key}y'))
        return ret

def part2():
    s = z3.Solver()

    nodes = defaultnodedict()

    for line in input:
        element, location = line.split(' is ')
        if location.startswith('at '):
            x, y = tuple(map(int, location[3:].split(',')))
            
            s.add(nodes[element][0] == x)
            s.add(nodes[element][1] == y)

        elif 'from' in location:
            coords, from_ref = location.split(' from ')
            dx, dy = map(int, coords.split(','))
            
            s.add(nodes[element][0] == nodes[from_ref][0] + dx)
            s.add(nodes[element][1] == nodes[from_ref][1] + dy)

        else:
            r1, r2 = location[8:].split(' and ')

            s.add(2 * nodes[element][0] == nodes[r1][0] + nodes[r2][0])      
            s.add(2 * nodes[element][1] == nodes[r1][1] + nodes[r2][1])      

    assert s.check() == z3.sat
    
    m = s.model()
    return f'{m[nodes['X'][0]]},{m[nodes['X'][1]]}'

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
