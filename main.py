import os
from math import isqrt


def main():
    din = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    dout = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(din)[0][:-3]
    ns = list(map(int, open(f'{din}/{name}.in', 'rb').read().split()))
    if not ns:
        open(f'{dout}/{name}.out', 'w').write('')
        return
    lim = max(ns)
    # Odd-only sieve: O[i] (0 <= i < L) stands for the value 2i+1; 1 means prime.
    # O[0] = 0 (1 is not prime). The prime 2 is added to every answer for N >= 3.
    L = (lim + 1) >> 1
    O = bytearray([1]) * L
    if L:
        O[0] = 0
    r = isqrt(max(2 * L - 1, 1))
    for i in range(1, (r - 1) // 2 + 1):
        if O[i]:
            start = 2 * i * (i + 1)  # index of (2i+1)^2
            if start < L:
                O[start::2 * i + 1] = bytearray((L - 1 - start) // (2 * i + 1) + 1)
    # one forward sweep over the sorted distinct queries; N <= 2 has no primes below
    # it, and every N >= 3 gains the prime 2 exactly once, so the hot loop stays bare
    ans = {}
    cum = 0
    prev = 0
    for x in sorted(set(ns)):
        if x > 2:
            if x > prev:
                cum += O.count(1, prev >> 1, x >> 1)
                prev = x
            ans[x] = cum + 1
        else:
            ans[x] = 0
    get = ans.__getitem__
    with open(f'{dout}/{name}.out', 'w') as f:
        f.write('\n'.join(map(str, map(get, ns))) + '\n')


main()