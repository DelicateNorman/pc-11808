"""Exact independent Bloch-space tests for the two reference regimes."""

from fractions import Fraction as Q


def mul(x, y):
    return x[0] * y[0] - x[1] * y[1], x[1] * y[0] + x[0] * y[1]


def average(z, weights):
    x = (1, 0)
    a = b = 0
    for w in weights:
        a += w * x[0]
        b += w * x[1]
        x = mul(x, z)
    return a, b


# On the equator only the second harmonic occurs. The relative gate phase
# squared is x and x+x^-1 is not an algebraic integer, hence no period.
x = (Q(-3, 5), Q(4, 5))
assert 2 * x[0] == Q(-6, 5)
assert average(x, (Q(5, 16), Q(6, 16), Q(5, 16))) == (0, 0)
assert average(x, (Q(1, 3),) * 3) != (0, 0)


# Orbit of three longitudes separated by 120 degrees. Represent a+b*omega
# where omega^2+omega+1=0. The first two harmonics both vanish.
def third(weights, k):
    v = [0] * 3
    for i, w in enumerate(weights):
        v[i * k % 3] += w
    return v[0] - v[2], v[1] - v[2]


for p, z in [(Q(1, 4), Q(1, 3)), (Q(0), None)]:
    zsq = z * z if z else Q(1, 3)
    for k in (1, 2):
        assert third((Q(1, 3),) * 3, k) == (0, 0)
    assert p + (1 - p) * zsq == (1 - p) * (1 - zsq) / 2 == Q(1, 3)
print(
    "equatorial nonperiodic boundary, wrong weights, subcap and no-reference cases OK"
)
