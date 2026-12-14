from collections import defaultdict
from heapq import heappop, heappush

from aoc import Point, Up, Down, Left, Right, single

DIRECTIONS = [Up, Down, Left, Right]


class Region:
  def __init__(self, s):
    self.paths = set()
    self.robots = set()
    self.shelters = set()
    for y, row in enumerate(s.strip().split('\n')):
      for x, char in enumerate(row):
        point = Point(x, y)
        if char == '.':
          self.paths.add(point)
        elif char == '@':
          self.robots.add(point)
        elif char == 'S':
          self.shelters.add(point)
    self.xmax = x
    self.ymax = y
    self.reachable = self.paths | self.robots | self.shelters
    self.adj = self.get_adj()
    self.adj2 = self.get_adj2()
    self.robotsL = sorted(self.robots)
    self.sheltersL = self.find_shelters()
    self.min_distances = self.get_min_distances()

  def get_adj(self):
    adj = defaultdict(list)
    for point in self.reachable:
      for direction in DIRECTIONS:
        neighbor = point + direction
        if neighbor in self.reachable:
          adj[point].append(neighbor)
    return adj

  def get_adj2(self):
    adj2 = defaultdict(list)
    for point in self.reachable:
      if point.x % 2 == 1 and point.y % 2 == 1:
        continue
      neighbors = self.adj[point]
      assert len(neighbors) == 2
      adj2[neighbors[0]].append(neighbors[1])
      adj2[neighbors[1]].append(neighbors[0])
    return adj2

  def find_shelters(self):
    can_reach = {}
    shelters = []
    for robot in self.robotsL:
      current = [robot]
      visited = set(current)
      pending = set()
      while current:
        for point in current:
          for direction in DIRECTIONS:
            neighbor = point + direction
            if neighbor in visited:
              continue
            if neighbor in self.reachable:
              visited.add(neighbor)
              pending.add(neighbor)
        current = list(pending)
        pending.clear()
      can_reach[robot] = visited
      shelter = single(point for point in can_reach[robot]
                       if point in self.shelters)
      shelters.append(shelter)
    assert len(set().union(*can_reach.values())) == sum(len(s) for s in can_reach.values())
    return shelters

  def get_fewest(self, index):
    robot = self.robotsL[index]
    current = [robot]
    visited = set(current)
    pending = set()
    instructions = 0
    while True:
      instructions += 2
      for point in current:
        for neighbor in self.adj2[point]:
          if neighbor in visited:
            continue
          if neighbor in self.shelters:
            return instructions
          visited.add(neighbor)
          pending.add(neighbor)
      current = list(pending)
      pending.clear()

  def sum_all_fewest(self):
    return sum(self.get_fewest(i) for i in range(len(self.robots)))

  def get_min_distances(self):
    min_distances = {}
    for shelter in self.sheltersL:
      current = [shelter]
      visited = {shelter: 0}
      pending = set()
      steps = 0
      while current:
        steps += 1
        for point in current:
          for neighbor in self.adj[point]:
            if neighbor in visited:
              continue
            visited[neighbor] = steps
            pending.add(neighbor)
        current = list(pending)
        pending.clear()
      min_distances.update(visited)
    return min_distances

  def broadcast_fewest(self):
    pq = []
    start_heuristic = sum(robot.manhattan_distance(shelter)
                          for robot, shelter in
                          zip(self.robotsL, self.sheltersL))
    start_positions = tuple(self.robotsL)
    start_instructions = 0
    start_state = (start_positions, start_instructions)
    heappush(pq, (start_heuristic, start_state))
    best = {start_positions: start_heuristic}
    best_result = float('inf')
    while True:
      heuristic, (robots, instructions) = heappop(pq)
      if best_result < heuristic:
        return best_result
      next_instructions = instructions + 1
      for direction in DIRECTIONS:
        next_robots = []
        for robot in robots:
          candidate = robot + direction
          if candidate in self.adj[robot]:
            next_robots.append(candidate)
          else:
            next_robots.append(robot)
        next_positions = tuple(next_robots)
        max_distance = max(self.min_distances[position]
                           for position in next_positions)
        if max_distance == 0:
          if next_instructions < best_result:
            best_result = next_instructions
          continue
        next_heuristic = next_instructions + max_distance
        if next_heuristic >= best.get(next_positions, float('inf')):
          continue
        best[next_positions] = next_heuristic
        heappush(pq, (next_heuristic,
                      (next_positions, next_instructions)))

  def display(self):
    for y in range(self.ymax + 1):
      for x in range(self.xmax + 1):
        point = Point(x, y)
        if point in self.paths:
          print('.', end='')
        elif point in self.robots:
          print('@', end='')
        elif point in self.shelters:
          print('S', end='')
        else:
          print('#', end='')
      print()


def parse_file(file):
  with open(file) as f:
    sections = f.read().strip().split('\n\n')
  return [Region(section) for section in sections]


def part1(regions):
  result = 1
  for region in regions:
    result *= region.sum_all_fewest()
  return result

def part2(regions):
  result = 1
  for region in regions:
    result *= region.broadcast_fewest()
  return result


test_regions = parse_file('testinput10.txt')
# assert [region.sum_all_fewest() for region in test_regions] == [28, 36, 48]
assert part1(test_regions) == 48384
# assert [region.broadcast_fewest() for region in test_regions] == [21, 16, 34]
assert part2(test_regions) == 21 * 16 * 34

real_regions = parse_file('input10.txt')
print('Day 10 part 1:', part1(real_regions))
print('Day 10 part 2:', part2(real_regions))
