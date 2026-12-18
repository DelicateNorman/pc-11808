# PC-11808 · Few measurement bases from phases

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[Proof, 14 pages](proof.pdf) · [Checks](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Selected technical excerpts](trace.jsonl)

Two partial results for [PC-11808](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11808). We do not determine the unrestricted minimum.

* For $d>5$, a group phase 2-design of size $d(d+1)$ containing even one orthonormal basis forces $d+1$ to be a prime power. This excludes a commuting orbit for the $d+1$ other bases of a $d+2$ design in every target dimension, without assuming a coset partition. See [statement](statement.md), [measurements](bridge.md), [support cap](spectral.md), [slices](slices.md), [small cases](boundary.md), [graph](graph.md), [omitted difference](missing.md) and [noninjective branch](reflected.md).
* For the coordinate basis plus consecutive applications of one diagonal unitary to a Fourier basis, arbitrary phases and positive weights, the exact count in dimension 14 is 21 including the coordinate basis. See [ratio argument](powers.md), [finite test](short.md), [normalization](normalization.md), [two searches](census.md) and [explicit gate](check.md). The number 21 as an upper bound is old. [Context and sources](context.md).

The first theorem is analytic. The second uses the following finite exclusion. From this directory with assertions enabled (tested on Linux, g++ 13.3, Python 3.12.3, SymPy 1.14.0):

~~~sh
g++ -O3 -std=c++17 -Wall -Wextra -pedantic differences.cpp -o differences
g++ -O2 -std=c++17 -Wall -Wextra -pedantic sums.cpp -o sums
./differences
./sums
python3 -IB audit.py
python3 -B moment.py
python3 -IB positive.py
~~~

The first two outputs should agree with each other and the corresponding tables in [check_output.txt](check_output.txt). Only [moment.py](moment.py) needs SymPy. The optional PDF build uses [render.py](render.py), Pandoc, pdfLaTeX and the packages in [layout.tex](layout.tex).

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, proofs, implementation, tests and writing. Python, SymPy, C++, g++, GitHub CLI, arXiv, OpenAlex, DataCite, Ruff, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0. Code Apache-2.0.
