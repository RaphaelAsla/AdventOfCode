""" Advent Of Code 2026 : 2 """

from aoctools import *


def main(aocd: AOCD):
    inp = list(aocd.as_str)

    a = 0
    b = 0

    colors = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}

    res = [] 
    for seq in (inp, sorted(inp, key=lambda c: (c == inp[0], colors[c]), reverse=True)):
        total = pos = 0
        for c in seq:
            total += (colors[c] - pos - 1) % 6 + 1
            pos = colors[c]
        res.append(total)
    a, b = res
    
    aocd.p1(a)
    aocd.p2(b)

if __name__ == '__main__':
    import time
    start = time.time()
    aocd = AOCD(2026, 2)
    main(aocd)
    print(f'Time Taken: {time.time() - start} seconds')
