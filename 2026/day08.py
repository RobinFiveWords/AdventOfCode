import numpy as np

BIG = 100000000000000


def parse_file(file):
  with open(file) as f:
    lines = f.read().strip().split('\n')
  seed = lines[0].split()[1]
  start = int(lines[1].split()[-1])
  length = int(lines[2].split()[-1])
  return seed, start, length


class Password:
  triangular = None

  def __init__(self, file):
    self.seed, self.start, self.length = parse_file(file)
    self.results = [self.seed]

  def run_brute_force(self):
    N = 1
    while len(self.results[-1]) < self.start + self.length - 1:
      copy_this = self.results[-1][N-1:N+N-1]
      self.results.append(self.results[-1] + copy_this[::-1])
      N += 1
    return self.results[-1][self.start-1:self.start+self.length-1]

  # Plan for part 2:
  # By computing triangular numbers we can determine the positions of the
  # {length} letters in the actual password, the roughly 10M cutoff points
  # along the way, and the step on which each range was written.
  # Then we can refold each letter through all its previous steps until it
  # reaches a position we already computed.

  def fold(self):
    high_end = BIG + self.start + self.length
    if self.triangular is None:
      inc = np.arange(int((2.001 * high_end) ** 0.5))
      type(self).triangular = inc * (inc + 1) // 2
    cutoffs = self.triangular + len(self.seed)
    actual = list(range(high_end - self.length - 1, high_end - 1))
    out = []
    cache = self.results[-1]
    for a in actual:
      while a >= len(cache):
        step = np.searchsorted(cutoffs, a, side='right')
        top = cutoffs[step]
        a = step - 1 + top - a - 1
      out.append(cache[a])
    return ''.join(out)


test_password = Password('testinput08.txt')
assert test_password.run_brute_force() == 'dceacbed'
assert test_password.fold() == 'edebcaac'

real_password = Password('input08.txt')
print('Day 8 part 1:', real_password.run_brute_force())
print('Day 8 part 2:', real_password.fold())
