from dataclasses import dataclass

@dataclass
class Map:
  bits: int
  rows: int
  cols: int

  def get_target(self, size):
    assert 0 < size < min(self.rows, self.cols)
    target = 1
    target <<= size
    target += 1
    other_side = target << size * self.cols
    return target | other_side

  def count_squares(self):
    squares = 0
    for size in range(1, min(self.rows, self.cols)):
      target = self.get_target(size)
      for _ in range(self.rows - size):
        current = target
        for _ in range(self.cols - size):
          if current & self.bits == current:
            squares += 1
          current <<= 1
        target <<= self.cols
    return squares

  def get_target2(self, size):
    assert 0 < size < min(self.rows, self.cols)
    target = [1, 1 << size]
    target += bitshift_list(target, size * self.cols)
    return target

  def count_squares2(self):
    # start from the four corners of the square
    # then each "rotation" in range(size) adjusts each corner
    # along the edge of the square:
    #   smallest << 1
    #   second smallest << m.cols
    #   second largest >> m.cols
    #   largest >> 1
    # after all rotations checked, advance the square
    squares = 0
    for size in range(1, min(self.rows, self.cols)):
      target = self.get_target2(size)
      for _ in range(self.rows - size):
        current = target
        for _ in range(self.cols - size):
          temp = current
          for _ in range(size):
            test = sum(temp)
            if test & self.bits == test:
              squares += 1
            temp = [
              temp[0] << 1,
              temp[1] << self.cols,
              temp[2] >> self.cols,
              temp[3] >> 1,
            ]
          current = bitshift_list(current, 1)
        target = bitshift_list(target, self.cols)
    return squares

  def display(self):
    working = self.bits
    for _ in range(self.rows):
      for _ in range(self.cols):
        if working % 2 == 1:
          print('#', end='')
        else:
          print('.', end='')
        working >>= 1
      print()

def parse_file(file):
  with open(file) as f:
    return f.read().strip()

def parse_string(s):
  lines = s.strip().split('\n')
  rows = len(lines)
  assert len(set(map(len, lines))) == 1
  cols = len(lines[0])
  bits = 0
  for char in s[::-1]:
    if char == '\n':
      continue
    bits <<= 1
    if char == '#':
      bits += 1
  return Map(bits, rows, cols)

def bitshift_list(L, n):
  return [element << n for element in L]

test_filled = parse_string("""
#####
#####
#####
#####
#####
""")
assert test_filled.count_squares() == 30

test_filled2 = parse_string("""
#######
#######
#######
#######
#######
#######
#######
""")
assert test_filled2.count_squares2() == 196

m = parse_string(parse_file('input03.txt'))

print('Day 3 part 1:', m.count_squares())
# print('Day 3 part 2:', m.count_squares2())

# Alternate approach - match opposite sides (only one copy)
# Collect all pairs of points whose slope is finite and non-negative
# Sort each pair so the leftmost point is first
# Group the pairs by the difference between the points
# Multiply the difference between the points by i
# Add that result to the left point in each pair
# Count how many left points in each group match those values

def parse_string2(s):
  rows = s.strip().split('\n')
  points = []
  for y, row in enumerate(rows):
    for x, char in enumerate(row):
      if char == '#':
        points.append(complex(x, y))
  return points

i = complex(0, 1)

from collections import defaultdict

def collect_pairs(points):
  pairs = defaultdict(list)
  for p1 in points:
    for p2 in points:
      if p1 == p2:
        continue
      if p1.real == p2.real or p1.real > p2.real or p1.imag > p2.imag:
        continue
      pairs[p2 - p1].append((p1, p2))
  return pairs

def count_squares(pairs):
  squares = 0
  for diff, pair_list in pairs.items():
    if len(pair_list) == 1:
      continue
    normal = diff * i
    left_points = [pair[0] for pair in pair_list]
    shifted = [point + normal for point in left_points]
    squares += len(set(left_points) & set(shifted))
  return squares

points = parse_string2(parse_file('input03.txt'))
pairs = collect_pairs(points)
print('Day 3 part 2:', count_squares(pairs))
