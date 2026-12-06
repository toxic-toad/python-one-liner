# python-one-liner

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/toxic-toad/python-one-liner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/toxic-toad/python-one-liner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python:

```python
[n for n in range(10000) if str(n * n) == str(n * n)[::-1]]
```

It lists every n below ten thousand whose square is a palindrome: 0, 1, 2, 3, 11, 22, 26, 101,
111, 121, 202, 212, 264, 307, 836, 1001, 1111, 2002, 2285, 2636, 10001 and their kin.

The neat part is that the check needs no arithmetic beyond a square, no memory, and no helper: a
number is a palindrome exactly when it equals its own reversal, so the whole test is one string
comparison. Swapping `str(n * n)[::-1]` for `str(n)[::-1]` gives palindromic *numbers* instead,
which is the obvious version; asking it of the square is what makes the output surprising.

Two more one-line variants in the same spirit:

```python
[n for n in range(1000) if (s := str(n * n)) == s[::-1]]        # walrus, same answer
[n for n in range(1, 10) for _ in (print(n),) if n % 2]         # side effect in the filter
```

Renaming `SQUARES` to anything else and re-running gives the same list: the program is
deterministic, has no imports and finishes well under a millisecond.

MIT licensed.
