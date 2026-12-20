

from aoc import parse_ints, combine_ranges

class Logistics:
  def __init__(self, file):
    with open(file) as f:
      lines = f.read().strip().split('\n')
    self.instructions = []
    for line in lines:
      args = parse_ints(line, negative = True)
      tokens = line.split()
      if tokens[3] == '+':
        args.insert(1, False)
      elif tokens[3] == '-':
        args.insert(1, True)
      else:
        raise ValueError(f"Unexpected binary operator '{tokens[3]}'")
      if len(tokens) == 9:
        if tokens[7] == '<':
          args.append(False)
        elif tokens[7] == '>':
          args.append(True)
        else:
          raise ValueError(f"Unexpected comparison operator '{tokens[7]}'")
      self.instructions.append(args)
    self.acc = None
    self.targets = None

  def run(self, initial):
    self.acc = initial
    for instruction in self.instructions:
      if len(instruction) == 4:
        val, gt = instruction[2:]
        if gt and self.acc <= val or not gt and self.acc >= val:
          continue
      val, sub = instruction[:2]
      if sub:
        self.acc = val - self.acc
      else:
        self.acc += val
    return self.acc


test_logistics = Logistics('testinput11.txt')
assert test_logistics.run(2026) == 3545

real_logistics = Logistics('input11.txt')
print('Day 11 part 1:', real_logistics.run(2026))


"""
Handle as ranges, like (123, 456).

For each AFTER range:

Compute the BEFORE range.
If no condition, we're done, the BEFORE range is appended to the output.
If condition:

The subrange of the BEFORE range that satisfies the condition
is appended to the output.
The subrange of the AFTER range that does not satisfy the condition
is appended to the output.

If add:
After = Before + Value
Before = After - Value
If sub:
After = Value - Before
Before = Value - After
"""

def undo_range(range_, value, subtract):
  return tuple(sorted((after - value) * (-1) ** subtract for after in range_))

def filter_before_range(range_, threshold, greater_than):
  lo, hi = range_
  if greater_than:
    if threshold >= hi:
      return None
    if threshold < lo:
      return range_
    return (threshold + 1, hi)
  else:
    if threshold <= lo:
      return None
    if threshold > hi:
      return range_
    return (lo, threshold - 1)

def filter_after_range(range_, threshold, greater_than):
  lo, hi = range_
  if greater_than:
    if threshold >= hi:
      return range_
    if threshold < lo:
      return None
    return (lo, threshold)
  else:
    if threshold <= lo:
      return range_
    if threshold > hi:
      return None
    return (threshold, hi)

def undo_instruction(instruction, ranges):
  value, subtract = instruction[:2]
  befores = [undo_range(after, value, subtract) for after in ranges]
  if len(instruction) == 2:
    return befores
  threshold, greater_than = instruction[2:]
  out = []
  for before in befores:
    pass_range = filter_before_range(before, threshold, greater_than)
    if pass_range:
      out.append(pass_range)
  for after in ranges:
    fail_range = filter_after_range(after, threshold, greater_than)
    if fail_range:
      out.append(fail_range)
  return combine_ranges(out)

def undo_instructions(instructions, target):
  ranges = [(target, target)]
  for instruction in reversed(instructions):
    ranges = undo_instruction(instruction, ranges)
  return ranges

def size_ranges(ranges):
  return sum(r[1] - r[0] + 1 for r in ranges)

def part2(logistics, target=2026):
  return size_ranges(undo_instructions(logistics.instructions, target))

assert 40 == part2(test_logistics)

print('Day 11 part 2:', part2(real_logistics))
