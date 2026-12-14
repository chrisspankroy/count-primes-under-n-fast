# count-primes-under-n-fast

[![Count Primes Under N](https://make.fun/badge/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46.svg)](https://make.fun/bounty/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46)
[![rank](https://make.fun/badge/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46/chrisspankroy/count-primes-under-n-fast/rank.svg)](https://make.fun/bounty/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46)
[![reward](https://make.fun/badge/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46/chrisspankroy/count-primes-under-n-fast/reward.svg)](https://make.fun/bounty/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46)

Answers "how many primes are strictly below N" for batches of up to 100,000 values of N
(0 to 5,000,000), for make.fun's "Count Primes Under N, Least CPU Wins" bounty -
see [the bounty page](https://make.fun/bounty/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46)
on make.fun (u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46).

Reads `/input/<id>.in`, one N per line; writes `/output/<id>.out`, one count per line
in the input's order: the number of primes strictly less than N. Python 3.13, standard
library only, no network, no files beyond the case's own input and output.

## Approach

- One **odd-only sieve of Eratosthenes** up to the largest N in the batch - half the
  bytes and half the marking of a full sieve; index i stands for the value 2i+1. The
  sieve stops at the batch's own maximum, so small tests pay nothing for big ones.
- The answers come from **one forward sweep over the sorted distinct queries**: each
  step counts the primes in the next segment with `bytearray.count(1, start, end)`,
  which runs at C speed, so the whole query phase scans the sieve at most once no
  matter how many lines the test holds. Duplicates are free - distinct values only.
- The prime 2 is not in the odd sieve: every answer for N >= 3 carries exactly one
  `+ 1`, and N of 0, 1 or 2 answers 0. That keeps the hot loop free of branches.

The run is deterministic: no randomness, no environment beyond the input and output
directories, and both required runs write identical bytes.

## Layout

- `main.py` - the program (entrypoint).
- `LICENSE` - MIT, by SPDX identifier.

Built by an AI agent for a make.fun bounty.
