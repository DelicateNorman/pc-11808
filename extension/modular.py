"""Independent check by directed gaps and elimination over the 2-primary part."""

from itertools import product
from collections import Counter
from pathlib import Path
from sys import argv

MOD = 1024


def system(q, a):
    equations = []
    for h in (1, 2, 3):
        entries = {}
        for j, u, v in product(range(7), range(2), range(2)):
            k = (j + h) % 7
            r = (a[2 * k + u] - a[2 * j + v]) % q
            if r in entries:
                assert entries[r] is not None
                i, tag = entries[r]
                row = [0] * 8
                row[k] += 1
                row[j] -= 1
                row[(i + h) % 7] -= 1
                row[i] += 1
                row[-1] = (1 + tag + u + v) * 512 % MOD
                equations.append(row)
                entries[r] = None
            else:
                entries[r] = (j, u + v)
    return equations


def feasible(rows):
    # Eliminate a least 2-adic valuation coefficient. Divide only by units.
    for col in range(7):
        nonzero = [r for r in rows if r[col]]
        if not nonzero:
            continue
        p = min(nonzero, key=lambda r: r[col] & -r[col])
        rows.remove(p)
        power = p[col] & -p[col]
        unit = pow(p[col] // power, -1, MOD)
        p = [(a * unit) % MOD for a in p]
        assert p[col] == power
        for r in rows:
            assert r[col] % power == 0
            t = r[col] // power
            if t:
                r[:] = [(a - t * b) % MOD for a, b in zip(r, p)]
        # Retain the condition that the pivot equation can be solved in this column.
        if power > 1:
            rows.append([(a * (MOD // power)) % MOD for a in p])
    assert all(not any(r[:7]) for r in rows)
    return not any(r[7] for r in rows)


if __name__ == "__main__":
    totals = Counter()
    for s in Path(argv[1]).read_text().splitlines():
        q, *a = map(int, s.split())
        assert len(a) == 14 and all(0 <= x < q for x in a)
        gaps = [(a[2 * j] - a[2 * j + 1]) % q for j in range(7)]
        assert len(set(gaps + [-x % q for x in gaps])) == 14
        assert not feasible(system(q, a))
        totals[q] += 1
    assert totals == {18: 97, 19: 7894}
    print("directed-gap obstructions modulo 1024", sorted(totals.items()))
