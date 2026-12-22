"""
Problem: Q0.83 - Inverted Ascending Number Triangle Pattern
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-22
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
  
  n= int (input ())
  i=0
  for row in range (1,n+1):
    for col in range(row,n+1):
      print(col,end="")
    print()
     
  

if __name__ == '__main__':
    main()
