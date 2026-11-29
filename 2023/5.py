""" Advent Of Code 2023 : 5 """

from aoctools import *

def seed_map(inp, dest, source, n):
    if inp >= source + n or inp < source:
        return None
    return inp + dest - source


def main(aocd: AOCD):
    #aocd.get_example()
    inp = aocd.slist_split_at('\n\n')

    a = 1e10
    b = 1e10

    seeds = [*map(int, inp[0].split(':')[1].strip().split(' '))]

    maps = [[[int(n) for n in line.split()] for line in block.split('\n')[1:]] for block in inp[1:]]

    for seed in seeds:
        for m in maps:
            for r in m:
                if (v := seed_map(seed, r[0], r[1], r[2])) is not None:
                    seed = v
                    break
        a = min(a, seed)

   
    pairs = list(zip(seeds[::2], seeds[1::2]))
    #ranges = [range(p[0], p[0] + p[1] + 1) for p in pairs]

    aocd.p1(a)
    #aocd.p2(b)

if __name__ == '__main__':
    import time
    start = time.time()
    aocd = AOCD(2023, 5)
    main(aocd)
    print(f'Time Taken: {time.time() - start} seconds')
