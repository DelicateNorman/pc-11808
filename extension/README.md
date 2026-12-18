# Exact short measurement orbits · Supplement to [#3041](https://github.com/OpenRSI-Foundation/physics-commons/issues/3041)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal contributions (50% each): supervision and computing resources.

[14-page proof](proof.pdf) · [Results](statement.md) · [Checks](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Timed technical excerpts](trace.jsonl)

* The short-orbit reduction now applies to arbitrary starting bases, even without measuring a reference basis. [Projection model](orbit.md), [support proof](overlap.md), [sharp threshold](kneser.md), [measurement criterion](measurement.md), [reference cases](axis.md).
* In dimension 14 the minimum including the reference is 21 over either six-parameter Fourier family. All members obey the lower bound, with equality available in each family. This does not determine the unrestricted minimum. [Seed families](phases.md), [transpose](transpose.md), [period](period.md), [normalization](pairs.md), [phase contradictions](constraints.md), [exhaustion](search.md), [modular alternative](modular.md). This part also uses the [original undeformed result](../proof.pdf).

From this directory with assertions enabled (tested with Python 3.12.3 and g++ 13.3). To check the archived candidates and the positive controls:

~~~sh
python3 -IB compare.py
python3 -IB collisions.py capacity.txt
python3 -IB modular.py capacity.txt
python3 -B control.py
python3 -IB qubit.py
~~~

For a full replay, regenerate the two lists and compare them with the archive. Counts on standard error differ at intermediate depths because the blocks are visited in different orders.

~~~sh
g++ -std=c++17 -Wall -Wextra -O3 gaps.cpp -o gaps
g++ -std=c++17 -Wall -Wextra -O3 independent.cpp -o independent
./gaps > first.txt
./independent > second.txt
python3 -IB compare.py first.txt second.txt
~~~

The proof excludes only the families stated. Neither a membership classification of all complex Hadamards nor nonexistence of general designs follows. The optional PDF build uses [render.py](render.py), Pandoc and pdfLaTeX with [layout.tex](../layout.tex).

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, proofs, implementation, checks and writing, Python, g++, GitHub CLI, arXiv, OpenAlex, DataCite, Ruff, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0, code Apache-2.0.
