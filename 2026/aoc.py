#!/usr/bin/env python
# aoc.py
# for Advent of Code 2026

import re


regex_digits = re.compile(r'\d+')
regex_digits_negative = re.compile(r'\-?\d+')


def parse_ints(s, negative=False):
  if negative:
    return [int(n) for n in regex_digits_negative.findall(s)]
  return [int(n) for n in regex_digits.findall(s)]
