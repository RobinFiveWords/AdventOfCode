#!/usr/bin/env python
# aoc.py
# for Advent of Code 2026

import collections
import re


regex_digits = re.compile(r'\d+')
regex_digits_negative = re.compile(r'\-?\d+')


def parse_ints(s, negative=False):
  if negative:
    return [int(n) for n in regex_digits_negative.findall(s)]
  return [int(n) for n in regex_digits.findall(s)]


P = collections.namedtuple('Point', ['x', 'y'])

class Point(P):
  def __add__(self, other):
    return Point(self.x + other.x, self.y + other.y)

  def manhattan_distance(self, other):
    return abs(self.x - other.x) + abs(self.y - other.y)


Origin = Point( 0,  0)
Up     = Point( 0, -1)
Down   = Point( 0,  1)
Left   = Point(-1,  0)
Right  = Point( 1,  0)


def single(vals):
  if isinstance(vals, map):
    vals = list(vals)
  unique = set(vals)
  assert len(unique) == 1, f'expecting exactly one value but received {vals}'
  return unique.pop()


def combine_ranges(ranges):
  ranges = sorted(ranges, key=lambda r: (r[0], -r[1]))
  output = []
  current_lo, current_hi = ranges[0]
  for next_lo, next_hi in ranges[1:]:
    if next_hi <= current_hi:
      continue
    if (next_lo - 1) <= current_hi:
      current_hi = next_hi
      continue
    else:
      output.append((current_lo, current_hi))
      current_lo, current_hi = next_lo, next_hi
  output.append((current_lo, current_hi))
  return output
