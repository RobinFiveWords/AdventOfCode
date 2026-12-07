import re

from aoc import parse_ints


class Location:
  locations = {}

  def __init__(self, s):
    tokens = s.split()
    self.commands = tokens[2:]
    self.identifier = tokens[0]
    self.locations[self.identifier] = self
    self.coordinates = None

  def __repr__(self):
    return f"{self.identifier} is {' '.join(self.commands)}"

  def run(self):
    if self.coordinates is not None:
      return self.coordinates

    # at _, _
    if self.commands[0] == 'at':
      self.coordinates = complex(*parse_ints(self.commands[1], negative=True))
    # between _ and _
    elif self.commands[0] == 'between':
      a = self.locations[self.commands[1]].run()
      b = self.locations[self.commands[3]].run()
      self.coordinates = (a + b) / 2
    # +_,-_ from _
    elif self.commands[1] == 'from':
      offset = complex(*parse_ints(self.commands[0], negative=True))
      other = self.locations[self.commands[2]].run()
      self.coordinates = offset + other
    return self.coordinates


def parse_file(file):
  with open(file) as f:
    return [Location(line) for line in f.read().strip().split('\n')]

def format_answer(z):
  return f'{int(z.real)},{int(z.imag)}'

test_locations = parse_file('testinput07.txt')
assert format_answer(Location.locations['SHOVEL'].run()) == '10185,13797'

Location.locations.clear()
real_locations = parse_file('input07.txt')
print('Day 7 part 1:', format_answer(Location.locations['SHOVEL'].run()))


# a cleaned-up version of my third approach to part 2

import sympy

regex = re.compile(r'[A-Z]+')

def solve(file, target='X'):
  with open(file) as f:
    s = f.read().strip()
  identifiers = sorted(set(regex.findall(s)))
  LI = len(identifiers)
  order = {identifier: i for i, identifier in enumerate(identifiers)}
  lines = s.split('\n')
  M = sympy.zeros(len(lines), LI + 2)
  for row, line in enumerate(lines):
    tokens = line.split()
    id1 = tokens[0]
    col1 = order[id1]
    if tokens[2] == 'at':
      M[row, col1] = 1
      M[row, LI:] = [parse_ints(tokens[3], negative=True)]
    elif tokens[3] == 'from':
      id2 = tokens[4]
      col2 = order[id2]
      M[row, col1] = 1
      M[row, col2] = -1
      M[row, LI:] = [parse_ints(tokens[2], negative=True)]
    elif tokens[2] == 'between':
      id2 = tokens[3]
      col2 = order[id2]
      id3 = tokens[5]
      col3 = order[id3]
      M[row, col1] = 2
      M[row, col2] = -1
      M[row, col3] = -1
  R, pivot_cols = M.rref()
  target_col = order[target]
  assert target_col in pivot_cols
  target_row = next(i for i, val in enumerate(R[:, target_col]) if val == 1)
  assert all(x == 0 for x in R[target_row, :target_col])
  assert all(x == 0 for x in R[target_row, target_col+1:-2])
  return ','.join(map(str, R[target_row, -2:]))

print('Day 7 part 2:', solve('input07.txt'))
