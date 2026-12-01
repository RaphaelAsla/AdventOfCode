""" Advent Of Code 2026 : 1 """

from aoctools import *
from collections import Counter
import math


def main(aocd: AOCD):
    inp = aocd.ilist

    counts = sorted(Counter(inp).values(), reverse=True)

    a = math.prod(counts[:3])
    b = math.prod(counts[-3:])

    aocd.p1(a)
    aocd.p2(b)

if __name__ == '__main__':
    import time
    start = time.time()
    aocd = AOCD(2026, 1)
    main(aocd)
    print(f'Time Taken: {time.time() - start} seconds')
