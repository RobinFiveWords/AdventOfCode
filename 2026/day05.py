import re


def append(value, A):
  shift = len(A)
  return value * 10 ** shift + int(A)

def multiply(value, A):
  return value * int(A)

def divide(value, A):
  return value // int(A)

def replace(value, A, B):
  return int(str(value).replace(A, B))

def to_oct(value):
  return int(oct(value)[2:])
to_oct.label = '[oct]'

def bksp(value):
  return value // 10
bksp.label = '[bksp]'


def parse_file(file):
  with open(file) as f:
    s = f.read().strip()
  appends = re.findall(r'\[([0-9]+)]', s)
  multiplys = re.findall(r'\[\*([0-9]+)\]', s)
  divides = re.findall(r'\[/([0-9+])\]', s)
  replaces = re.findall(r'\[([0-9]+)->([0-9]+)\]', s)
  is_oct = 'oct' in s
  is_bksp = 'bksp' in s

  functions = []
  for A in appends:
    f = lambda value, A=A: append(value, A)
    f.label = f'[{A}]'
    functions.append(f)
  for A in multiplys:
    f = lambda value, A=A: multiply(value, A)
    f.label = f'[*{A}]'
    functions.append(f)
  for A in divides:
    f = lambda value, A=A: divide(value, A)
    f.label = f'[/{A}]'
    functions.append(f)
  for A, B in replaces:
    f = lambda value, A=A, B=B: replace(value, A, B)
    f.label = f'[{A}->{B}]'
    functions.append(f)
  if is_oct:
    functions.append(to_oct)
  if is_bksp:
    functions.append(bksp)

  return functions


def possible(functions, max_presses, max_digits=4):
  max_value = int('9' * max_digits)
  seen = set((0,))
  paths = {0: ()}
  current = [(0, None)]
  pending = set()
  presses = 0
  while presses < max_presses:
    if not current:
      break
    for n, path in current:
      for func in functions:
        value = func(n)
        if value <= max_value and value not in seen:
          new_path = path + (func.label,) if path else (func.label,)
          paths[value] = new_path
          seen.add(value)
          pending.add((value, new_path))
    presses += 1
    current = list(pending)
    pending.clear()
  return paths


def sum_reachable(paths):
  return sum(n for n, path in paths.items())


test_functions = parse_file('testinput05.txt')
test_paths3 = possible(test_functions, 3)
assert sum_reachable(test_paths3) == 4268
test_paths = possible(test_functions, 9999)
assert sum_reachable(test_paths) == 35332647

real_functions = parse_file('input05.txt')
real_paths3 = possible(real_functions, 3)
real_paths = possible(real_functions, 9999)
print('Day 5 part 1:', sum_reachable(real_paths3))
print('Day 5 part 2:', sum_reachable(real_paths))


import time

def possible_extra_credit(functions, max_digits):
  start = time.perf_counter()
  max_value = int('9' * max_digits)
  seen = set((0,))
  current = [0]
  pending = set()
  presses = 0
  while current:
    for n in current:
      for func in functions:
        value = func(n)
        if value <= max_value and value not in seen:
          seen.add(value)
          pending.add(value)
    presses += 1
    current = list(pending)
    pending.clear()
  end = time.perf_counter()
  print(f"{max_digits} digits in {end - start:> 7.2f} seconds")
  return presses, sum(seen)
