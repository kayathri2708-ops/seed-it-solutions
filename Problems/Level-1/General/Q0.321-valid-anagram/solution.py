"""
Problem: Q0.321 - Valid Anagram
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
  if len(data)<2:
    return 
  s,t=data[0],data[1]
  if Counter (s)==Counter(t):
    print ("true")
  else:
    print ("false")
    

if __name__ == '__main__':
    main()
