"""Compare two normalized lists and the archived witness file."""

from hashlib import sha256
from math import gcd
from pathlib import Path
from sys import argv


def load(name):
    lines = Path(name).read_text().splitlines()
    assert len(lines) == len(set(lines)) == 7991
    for line in lines:
        q, *labels = map(int, line.split())
        assert q in (18, 19) and len(labels) == 14 and labels[:2] == [0, 1]
        assert all(0 <= a < q for a in labels)
        steps = [(y - x) % q for x, y in zip(labels[::2], labels[1::2])]
        assert len(set(steps)) == 7 and all(0 < 2 * r < q for r in steps)
        assert steps[1] == min(steps[1:]) and labels[2] <= (1 - labels[3]) % q
    return set(lines)


assert [sum(gcd(k, q) > 1 for k in range(1, (q + 1) // 2)) for q in range(15, 20)] == [
    3,
    3,
    0,
    5,
    0,
]
archive = load("capacity.txt")
for name in argv[1:]:
    assert load(name) == archive
print("distinct tuples", len(archive))
print("sorted SHA256", sha256(("\n".join(sorted(archive)) + "\n").encode()).hexdigest())
