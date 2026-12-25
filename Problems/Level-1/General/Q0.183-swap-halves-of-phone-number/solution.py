"""
Problem: Q0.183 - Swap Halves of Phone Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    phone=input ().strip()
    if len(phone) == 12:
      phone=phone [2:]
    mid = len(phone)//2
    swapped_phone=phone[mid:]+phone[:mid]
    print(swapped_phone)
    pass

if __name__ == '__main__':
    main()
