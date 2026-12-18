"""Force ten initial digits of the q=20 example; exercise both suffix searches."""

from itertools import product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

example = (0, 0, 1, 0, 7, 18, 2, 0, 12, 14, 4, 10, 15, 9)
head = example[:10]


def valid(y):
    a = [2 * j + 14 * x for j, x in enumerate(y)]
    return all(
        len({(a[(i + h) % 14] - a[i]) % 280 for i in range(14)}) == 14
        for h in range(1, 14)
    )


def tested(file, entry, declaration, loop):
    body, main = Path(file).read_text().split("int main() {")
    assert main and body.count(declaration) == 1 and body.count(loop) == 1
    # Only replace the final leaf action and impose the required prefix.
    a, b = body.split(declaration)
    b = b.split("}", 1)[1] if declaration.endswith("{") else b
    var = "y" if file.startswith("differences") else "row"
    leaf = (
        "if(k==14){for(int v:" + var + ') std::printf("%d ",v); std::puts(""); return;}'
    )
    code = (a + leaf + b).replace(loop, loop + "\n if(k<10 && x!=head[k]) continue;")
    code = "const int head[]={" + ",".join(map(str, head)) + "};\n" + code
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "suffix")
        run(
            ["g++", "-std=c++17", "-O2", "-x", "c++", "-", "-o", binary],
            input=code + "\nint main(){" + entry + "}\n",
            text=True,
            check=True,
        )
        output = run([binary], check=True, text=True, timeout=10, capture_output=True).stdout
    return sorted(tuple(map(int, line.split())) for line in output.splitlines())


expected = [head + x for x in product(range(20), repeat=4) if valid(head + x)]
assert example in expected
assert (
    tested(
        "differences.cpp",
        "Search(20,2).extend(2);",
        "if (k == d) {",
        "int x = __builtin_ctz(choices);",
    )
    == expected
)
assert (
    tested(
        "sums.cpp",
        "Q=20;C=2;mask=(1ULL<<Q)-1;Buckets b{};b[0]=b[1]=b[2]=bit(0);visit(2,b);",
        "if (k == 14) return;",
        "possible ^= 1ULL << x;",
    )
    == expected
)
print(
    "q=20: brute force and both searches agree on", len(expected), "of 160000 suffixes"
)
for y in expected:
    print(*y)
