"""
Problem: Q0.278 - Reverse Odd Length Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
  s=sys.stdin.read().strip()
  if s:
    words=s.split()
    result=[word[::-1]if len(word) %2!=0 else word for word in words]
    print(" ".join(result))
    pass

if __name__ == '__main__':
    main()
