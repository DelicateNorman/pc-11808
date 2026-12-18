"""Direct Haar moment and unitarity in Q[X]/Phi_280, X=exp(2*pi*i/280)."""

from functools import lru_cache
from itertools import product
from sympy import cyclotomic_poly, symbols

d, q, n = 14, 20, 280
poly = list(map(int, cyclotomic_poly(n, symbols("X"), polys=True).all_coeffs()))
terms = [(i, b) for i, b in enumerate(poly) if b]
assert terms[0] == (0, 1) and len(poly) == 97
y = [0, 0, 1, 0, 7, 18, 2, 0, 12, 14, 4, 10, 15, 9]
label = [14 * x + 2 * i for i, x in enumerate(y)]


def equals(histogram, value):
    # Subtract the target constant; monic polynomial long division.
    h = histogram.copy()
    h[0] -= value
    for k in range(n - 1, len(poly) - 2, -1):
        if h[k]:
            c = h[k]
            for i, b in terms:
                h[k - i] -= c * b
    return not any(h)


@lru_cache(None)
def moment_hist(u, v, weights):
    h = [0] * n
    for t, w in enumerate(weights):
        for ell in range(d):
            h[(t * u + ell * v) % n] += w
    return h


def exact(a, weights=(1,) * 20, ref=1, scale=1):
    # Multiply (1) by d+1; in the baseline each flat column contributes 1/280.
    # For controls, weights remain normalized: ref/15 + 14*sum(weights)/300 = scale.
    assert q * ref + d * sum(weights) == 300 * scale
    for i, j, k, ell in product(range(d), repeat=4):
        u = (a[i] + a[j] - a[k] - a[ell]) % n
        v = q * (i + j - k - ell) % n
        target = int(i == k and j == ell) + int(i == ell and j == k)
        target = scale * target - ref * int(i == j == k == ell)
        if not equals(moment_hist(u, v, weights), n * target):
            return False
    return True


for i, j in product(range(d), repeat=2):
    hist = [0] * n
    for x in range(d):
        hist[q * x * (j - i) % n] += 1
    assert equals(hist, d * int(i == j))
assert exact(label)
print("196 column products and 38416 tensor entries exact; degree", len(poly) - 1)
bad = label.copy()
bad[7] += 14
assert not exact(bad)
assert not exact([14 * x for x in y])
assert not exact([14 * x - 2 * i for i, x in enumerate(y)])
print("changed phase, omitted carry and reversed carry rejected")
assert not exact(label, (1, 3) + (2,) * 18, ref=2, scale=2)
assert not exact(label, (14,) * 20, ref=29, scale=15)
print("unequal Fourier probabilities and excess reference probability rejected")
