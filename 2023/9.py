""" Advent Of Code 2023 : 9 """

from aoctools import *

def nxt(xs):
    if not any(xs): return 0
    return xs[-1] + nxt([y - x for x, y in zip(xs, xs[1:])])

def main(aocd: AOCD):
    rows = aocd.irows

    a = 0
    b = 0

    for xs in rows:
        a += nxt(xs)
        b += nxt(xs[::-1])

    aocd.p1(a)
    aocd.p2(b)

if __name__ == '__main__':
    import time
    start = time.time()
    aocd = AOCD(2023, 9)
    main(aocd)
    print(f'Time Taken: {time.time() - start} seconds')
