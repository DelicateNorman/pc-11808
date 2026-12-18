"""Positive control for both search orders and both contradiction tests."""

from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from collisions import contradiction, equations
from modular import feasible, system

w = [0, 1, 1, 3, 0, 8, 12, 18, 7, 12, 0, 4, 18, 5]
sign = [1, 0, 0, 0, 0, 1, 1]


def suffix(name, loop, check):
    code = Path(name + ".cpp").read_text()
    assert code.count(loop) == 1
    code = code.replace(loop, loop + "\n" + check)
    driver = "q" if name == "gaps" else "n"
    init = "q=15; q<=19" if name == "gaps" else "n=15;n<=19"
    assert code.count(init) == 1
    code = code.replace(init, f"{driver}=20; {driver}<=20")
    code = "const int witness[]={" + ",".join(map(str, w)) + "};\n" + code
    with TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / "replay")
        run(
            ["g++", "-O2", "-std=c++17", "-x", "c++", "-", "-o", exe],
            input=code,
            text=True,
            check=True,
        )
        out = run([exe], capture_output=True, text=True, timeout=15, check=True)
        return {tuple(map(int, line.split())) for line in out.stdout.splitlines()}


# Fix j=0,1,2,3,4 only. In the second program this is not a contiguous prefix.
first = suffix(
    "gaps",
    "int x = __builtin_ctz(choices);",
    "if(k<5 && (x!=witness[2*k] || (x+r)%q!=witness[2*k+1])) continue;",
)
second = suffix(
    "independent",
    "if (gap!=dist) std::swap(x,y);",
    "if(i<5 && (x!=witness[2*i] || y!=witness[2*i+1])) continue;",
)
assert first == second and (20, *w) in first
# Direct distinct labeled differences in Z2 x Z7 x Z20.
X = [((i + sign[i // 2]) % 2, i // 2, v) for i, v in enumerate(w)]
assert (
    len(
        {
            ((i - u) % 2, (j - v) % 7, (x - y) % 20)
            for i, j, x in X
            for u, v, y in X
            if (i, j) != (u, v)
        }
    )
    == 182
)
rows, m = equations(20, w)
assert m == 2 and all(
    (sum(a * b for a, b in zip(row, sign)) - row[7]) % 2 == 0 for row in rows
)
assert contradiction(rows) is None and feasible(system(20, w))
print("q=20: both enumerators agree on", len(first), "capacity completions")
print("witness passes 182 ordered gaps and both phase checks")
