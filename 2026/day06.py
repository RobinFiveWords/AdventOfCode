from collections import defaultdict

from aoc import parse_ints


ONE_TWO_THREE = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TEST_ONE_TWO_THREE = {1: (11, 20), 2: (10, 22), 3: (12, 20)}


def parse_file(file):
  with open(file) as f:
    lines = f.read().strip().split('\n')
  adj = defaultdict(set)
  for line in lines:
    this, *others = parse_ints(line)
    for that in others:
      adj[this].add(that)
      adj[that].add(this)
  return adj

def find_center(adj):
  visited = {k for k, v in adj.items() if len(v) == 2}
  current = list(visited)
  pending = set()
  while len(current) > 1:
    for this in current:
      for that in adj[this]:
        if that not in visited:
          visited.add(that)
          pending.add(that)
    current = list(pending)
    pending.clear()
  return current[0]

def assign_coordinates(adj):
  side_length = int(len(adj) ** 0.5)
  row = [None] * side_length
  grid = [row[:] for _ in range(side_length)]
  coordinates = {}

  corners = [k for k, v in adj.items() if len(v) == 2]
  start = corners[0]
  first_edges = list(adj[start])
  grid[0][0] = start
  coordinates[start] = (0, 0)
  grid[0][1] = first_edges[0]
  coordinates[first_edges[0]] = (0, 1)
  grid[1][0] = first_edges[1]
  coordinates[first_edges[1]] = (1, 0)

  visited = set([start] + first_edges)
  current = first_edges
  pending = set()
  while current:
    for this in current:
      for that in adj[this]:
        if that not in visited:
          visited.add(that)
          pending.add(that)

    for p in pending:
      cs = [v for v in adj[p] if v in current]
      if len(cs) == 1:  # edge
        c = cs[0]
        cx, cy = coordinates[c]
        if cx == 0:
          new_x, new_y = 0, cy + 1
        else:  # cy == 0
          new_x, new_y = cx + 1, 0
      else:  # interior
        xs, ys = zip(*[coordinates[c] for c in cs])
        new_x = max(xs)
        new_y = max(ys)
      grid[new_x][new_y] = p
      coordinates[p] = (new_x, new_y)

    current = list(pending)
    pending.clear()

  return grid, coordinates


def distance(p1, p2):
  return (p2[0] - p1[0], p2[1] - p1[1])


def align_coordinates(coordinates, mapping):
  x12, y12 = distance(coordinates[1], coordinates[2])
  x13, y13 = distance(coordinates[1], coordinates[3])
  x23, y23 = distance(coordinates[2], coordinates[3])
  
  actual_x12, actual_y12 = distance(mapping[1], mapping[2])
  actual_x13, actual_y13 = distance(mapping[1], mapping[3])
  actual_x23, actual_y23 = distance(mapping[2], mapping[3])
  
  if x12 == actual_x12 and x13 == actual_x13 and x23 == actual_x23:
    # print('my x = x;', end=' ')
    if y12 == actual_y12 and y13 == actual_y13 and y23 == actual_y23:
      # print('my y = y; no flip or rotation')
      pass
    elif y12 == -actual_y12 and y13 == -actual_y13 and y23 == -actual_y23:
      # print('my y = -y; flip across x-axis')
      coordinates = {c: (x, -y) for c, (x, y) in coordinates.items()}
  elif x12 == -actual_x12 and x13 == -actual_x13 and x23 == -actual_x23:
    # print('my x = -x;', end=' ')
    if y12 == actual_y12 and y13 == actual_y13 and y23 == actual_y23:
      # print('my y = y; flip across y-axis')
      coordinates = {c: (-x, y) for c, (x, y) in coordinates.items()}
    elif y12 == -actual_y12 and y13 == -actual_y13 and y23 == -actual_y23:
      # print('my y = -y; rotate 180 degrees')
      coordinates = {c: (-x, -y) for c, (x, y) in coordinates.items()}
  elif x12 == actual_y12 and x13 == actual_y13 and x23 == actual_y23:
    # print('my x = y;', end=' ')
    if y12 == actual_x12 and y13 == actual_x13 and y23 == actual_x23:
      # print('my y = x; flip across main diagonal y = x')
      coordinates = {c: (y, x) for c, (x, y) in coordinates.items()}
    elif y12 == -actual_x12 and y13 == -actual_x13 and y23 == -actual_x23:
      # print('my y = -x; rotate 90 degrees counterclockwise')
      coordinates = {c: (-y, x) for c, (x, y) in coordinates.items()}
  elif x12 == -actual_y12 and x13 == -actual_y13 and x23 == -actual_y23:
    # print('my x = -y;', end=' ')
    if y12 == actual_x12 and y13 == actual_x13 and y23 == actual_x23:
      # print('my y = x; rotate 90 degrees clockwise')
      coordinates = {c: (y, -x) for c, (x, y) in coordinates.items()}
    elif y12 == -actual_x12 and y13 == -actual_x13 and y23 == -actual_x23:
      # print('my y = -x; flip across anti-diagonal y = -x')
      coordinates = {c: (-y, -x) for c, (x, y) in coordinates.items()}
  
  offset1 = distance(coordinates[1], mapping[1])
  offset2 = distance(coordinates[2], mapping[2])
  offset3 = distance(coordinates[3], mapping[3])
  assert offset1 == offset2 == offset3
  dx, dy = offset1
  return {c: (x + dx, y + dy) for c, (x, y) in coordinates.items()}


def format_result(d, k):
  return ','.join(map(str, d[k]))


test_adj = parse_file('testinput06.txt')
assert find_center(test_adj) == 6
test_grid, test_coordinates = assign_coordinates(test_adj)
test_aligned = align_coordinates(test_coordinates, TEST_ONE_TWO_THREE)
assert format_result(test_aligned, 7) == '12,22'

real_adj = parse_file('input06.txt')
real_grid, real_coordinates = assign_coordinates(real_adj)
real_aligned = align_coordinates(real_coordinates, ONE_TWO_THREE)
print('Day 6 part 1:', find_center(real_adj))
print('Day 6 part 2:', format_result(real_aligned, 2026))
