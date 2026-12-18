"""Boundary and normalization checks independent of the two deep searches."""

from fractions import Fraction as R
from itertools import product
from math import gcd


def tangent(a):
    # The four terms on page 5 have form w/(1+v*a).
    terms = [(4, 2), (6, 1), (2, -1), (1, -2)]
    at = sum(w / (1 + v * a) for w, v in terms)
    slope = -sum(w * v / (1 + v * a) ** 2 for w, v in terms)
    return slope, at + (R(1, 5) - a) * slope


left, u = tangent(R(3, 16))
right, v = tangent(R(1, 5))
assert left < 0 < right and min(u, v) > 12
assert u == R(11090714512, 922761125) and v == R(505, 42)
s, r, p = R(1732, 1000), R(1415, 1000), R(22, 7)
assert s * s < 3 and r * r > 2 and R(1, 3) + 2 * s / p - p * p / 600 > r
print("order-six tangents", u, v, "and order >=10 margin OK")


def maps(d, q):
    for row in product(range(q), repeat=d - 1):
        y = (0,) + row
        if all(
            len({(y[(i + h) % d] - y[i]) % q for i in range(d)}) == d
            for h in range(1, d)
        ):
            yield y


for d in (2, 3, 4, 5, 6):
    rows = list(maps(d, d + 1))
    non = [y for y in rows if len(set(y)) != d]
    assert bool(non) == (d in (3, 5))
    if d == 3:
        assert (0, 1, 1) in non
    if d == 5:
        assert (0, 1, 0, 2, 2) in non
    print("cyclic d", d, "maps fixing zero", len(rows), "noninjective", len(non))

for q, expected in zip(range(15, 20), (7, 8, 1, 6, 1)):
    bad = []
    for c0 in range(14):
        c = gcd(14, c0, q)
        count = 0
        for z in range(q):
            w = c0 + 14 * z
            units = [u for u in range(q) if gcd(u, q) == 1 and (u * w - c) % q == 0]
            assert bool(units) == (gcd(w, q) == c)
            count += not units
        bad.append(count)
    assert max(bad) == expected
    print("q", q, "maximum bad steps", max(bad))

# Test the actual angles in the finite reduction, including the wrap.
a = [0, 2, 18, 6, 106, 262, 40, 14, 184, 214, 76, 162, 234, 152]
for h in range(1, 14):
    gaps = {(a[(i + h) % 14] - a[i]) % 280 for i in range(14)}
    assert len(gaps) == 14 and len({x % 14 for x in gaps}) == 1
print("all 13 gate gap sets OK")
