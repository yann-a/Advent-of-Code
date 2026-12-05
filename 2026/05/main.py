from aoc import AOC
from itertools import product

aoc = AOC(5,  2026, __file__)

input = aoc.input.strip().split('\n')[0].split()
#input = aoc.get_example(0).strip().split('\n')[0].split()

class Microwave():
    def __init__(self, value = 0):
        self.value = value
    def append(self, value):
        self.value = self.value * 10 + value
    def mult(self, value):
        self.value = self.value * value
    def div(self, value):
        self.value = self.value // value
    def replace(self, f, t):
        self.value = int(str(self.value).replace(str(f), str(t)))
    def oct(self):
        oct_digits = []
        while self.value > 0:
            oct_digits.append(self.value % 8)
            self.value = self.value // 8
        if len(oct_digits) == 0:
            oct_digits = [0]
        self.value = int(''.join(map(str, oct_digits[::-1])))
    def bksp(self):
        self.value //= 10
    def button(self, button):
        prev_value = self.value

        button = button[1:-1]
        if len(button) == 1:
            self.append(int(button))
        elif button[0] == '*':
            self.mult(int(button[1:]))
        elif button[0] == '/':
            self.div(int(button[1:]))
        elif '->' in button:
            tokens = button.split('->')
            self.replace(int(tokens[0]), int(tokens[1]))
        elif button == 'oct':
            self.oct()
        elif button == 'bksp':
            self.bksp()
        else:
            print(f'Error parsing button {button}')

        if self.value >= 10_000:
            self.value = prev_value

def part1():
    s = set()
    for nb_instructions in range(4):
        for insts in product(input, repeat=nb_instructions):
            m = Microwave()
            for inst in insts:
                m.button(inst)
            s.add(m.value)
    return sum(s)

def part2():
    s = set([0])
    while True:
        new_s = set()
        for v in s:
            for button in input:
                m = Microwave(v)
                m.button(button)
                new_s.add(m.value)

        if all(ns in s for ns in new_s):
            break
        s |= new_s

    return sum(s)

p1_sol = part1()
p2_sol = part2()

# Submit
print('Part 1:', p1_sol)
#aoc.submit(1, p1_sol)
print('Part 2:', p2_sol)
#aoc.submit(2, p2_sol)
