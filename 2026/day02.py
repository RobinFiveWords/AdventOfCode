from collections import Counter, defaultdict
from itertools import pairwise

PATTERN = 'roygbv'

distances = defaultdict(dict)
for i, start in enumerate(PATTERN):
  for j, end in enumerate(PATTERN):
    distance = (j - i) % 6
    if distance == 0:
      distance = 6
    distances[start][end] = distance

def parse_file(file):
  with open(file) as f:
    return f.read().strip()

def total_distance(s):
  working = PATTERN[0] + s
  return sum(distances[start][end] for start, end in pairwise(working))

assert total_distance('obbvb') == 16
assert total_distance('roygbv') == 11
assert total_distance('vbgyor') == 30
assert total_distance('vvvvvv') == 35

order = PATTERN[0] + PATTERN[:0:-1]

def rearranged_difference(s):
  counts = Counter(s)
  freqs = [counts[char] for char in order]
  current = PATTERN[0]
  result = 0
  for char, freq in zip(order, freqs):
    if freq == 0:
      continue
    result += distances[current][char] + 6 * (freq - 1)
    current = char
  return result

assert rearranged_difference('rybryb') == 32
assert rearranged_difference('vrvbvg') == 33
assert rearranged_difference('groovyyoyo') == 55
assert rearranged_difference('roygbvroygbvroygbv') == 103

real_s = parse_file('input02.txt')
print('Day 2 part 1:', total_distance(real_s))
print('Day 2 part 2:', rearranged_difference(real_s))
