"""Construct explicit integral contradictions from unordered sums."""

from itertools import combinations_with_replacement, combinations
from collections import Counter, defaultdict
from pathlib import Path
from sys import argv


def equations(q, a):
    buckets = defaultdict(list)
    for i, j in combinations_with_replacement(range(14), 2):
        buckets[(i // 2 + j // 2) % 7, (a[i] + a[j]) % q].append((i, j))
    rows = []
    for entries in buckets.values():
        for (i, j), (k, ell) in combinations(entries, 2):
            r = [0] * 8
            r[i // 2] += 1
            r[j // 2] += 1
            r[k // 2] -= 1
            r[ell // 2] -= 1
            r[7] = (1 + i + j + k + ell) % 2
            rows.append(r)
    return rows, max(map(len, buckets.values()))


def contradiction(rows):
    # Each combination keeps a record of coefficients of original equations.
    work = [(r.copy(), {j: 1}) for j, r in enumerate(rows)]
    for col in range(7):
        while any(r[col] for r, c in work):
            p, w = min(
                ((r, c) for r, c in work if r[col]), key=lambda x: abs(x[0][col])
            )
            for r, c in work:
                if r is p or not r[col]:
                    continue
                t = r[col] // p[col]
                for j in range(8):
                    r[j] -= t * p[j]
                for j, b in w.items():
                    c[j] = c.get(j, 0) - t * b
            if sum(bool(r[col]) for r, c in work) == 1:
                work.remove((p, w))
                break
    for r, c in work:
        if r[:7] == [0] * 7 and r[7] % 2:
            return c
    return None


def verifies(rows, c):
    s = [sum(rows[i][k] * a for i, a in c.items()) for k in range(8)]
    return s[:7] == [0] * 7 and s[7] % 2 == 1


if __name__ == "__main__":
    types = Counter()
    sizes = Counter()
    for line in Path(argv[1]).read_text().splitlines():
        q, *a = map(int, line.split())
        rows, t = equations(q, a)
        proof = contradiction(rows)
        assert proof and verifies(rows, proof)
        assert not verifies(rows, {i: 2 * b for i, b in proof.items()})
        types[q, t] += 1
        sizes[sum(bool(b) for b in proof.values())] += 1
    assert types == {
        (18, 2): 28,
        (18, 3): 69,
        (19, 2): 1862,
        (19, 3): 5813,
        (19, 4): 219,
    }
    print("sum certificates and doubled-proof rejections", sum(types.values()))
    print("by order and largest bucket", sorted(types.items()))
    print("number of nonzero multipliers", sorted(sizes.items()))
