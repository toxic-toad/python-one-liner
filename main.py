"""Every n under 10,000 whose square reads the same backwards as forwards."""

SQUARES = [n for n in range(10000) if str(n * n) == str(n * n)[::-1]]

print(SQUARES)
assert SQUARES[:4] == [0, 1, 2, 3]
