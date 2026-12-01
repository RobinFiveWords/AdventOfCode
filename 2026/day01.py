# I mean, yes, I *could* use Counter().most_common()

def parse_file(file):
  with open(file) as f:
    lines = f.read().strip().split('\n')
  nums = [int(line) for line in lines]
  counts = {}
  for num in nums:
    if num in counts:
      counts[num] += 1
    else:
      counts[num] = 1
  return sorted(counts.items(), key=lambda x: x[1], reverse=True)

def score_top3(counts):
  return counts[0][0] * counts[1][0] * counts[2][0]

def score_bottom3(counts):
  return counts[-3][0] * counts[-2][0] * counts[-1][0]

assert score_top3(parse_file('testinput01.txt')) == 76 * 57 * 43
assert score_bottom3(parse_file('testinput01.txt')) == 45 * 78 * 55

print('Day 1 part 1:', score_top3(parse_file('input01.txt')))
print('Day 1 part 2:', score_bottom3(parse_file('input01.txt')))
