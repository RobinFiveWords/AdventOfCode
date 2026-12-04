

Q = set(('?',))

def parse_file(file):
  with open(file) as f:
    return f.read().strip().split('\n')

def min_instructions(s):
  for n in range(1, len(s)):
    if any(len(set(s[i::n]) - Q) > 1 for i in range(n)):
      continue
    return n
  return n + 1

assert sum(map(min_instructions, parse_file('testinput04.txt'))) == 16
assert min_instructions(''.join(parse_file('testinput04_2.txt'))) == 16

codes = parse_file('input04.txt')

print('Day 4 part 1:', sum(map(min_instructions, codes)))
print('Day 4 part 2:', min_instructions(''.join(codes)))
