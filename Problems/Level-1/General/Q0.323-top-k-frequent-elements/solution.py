"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
  data=sys.stdin.read().split()
  if not data:
    return 
  n=int(data[0])
  nums=list(map(int,data[1:n+1]))
  k=int(data[n+1])
  counts=Counter(nums)
  top_k=[item for item, _ in counts.most_common(k)]
  
  print (*top_k)
    

if __name__ == '__main__':
    main()
