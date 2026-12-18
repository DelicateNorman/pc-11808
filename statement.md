# Few measurement bases from phases

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Partial results for [PC-11808](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11808)

In dimension $d$, choose an orthonormal basis $a$ with probability $p_a>0$ and one of its vectors uniformly. Write $P_{aj}$ for the rank-one projectors. The target is
$$
 \sum_{a,j} p_a P_{aj}^{\otimes2}=\frac{I+\mathrm{Swap}}{d+1}.       \tag{1}
$$
The problem asks for the minimum number of bases when neither $d$ nor $d+1$ is a prime power. We prove two restrictions that apply directly to concrete measurement protocols.

**I. A commuting orbit.** Suppose $d>5$. If a design uses $d+2$ bases and the rays of $d+1$ of them form a single orbit of $d(d+1)$ distinct rays under commuting unitaries, then $d+1$ is a prime power. No orbit structure is required of the grouping into bases, and the probabilities need not be equal. In fact the corresponding group phase design must be of finite-field type as soon as it contains **one** orthonormal basis.

**II. A diagonal gate.** Use the coordinate basis and $M$ consecutive powers of one diagonal unitary acting on a finite abelian Fourier basis. For $M<3d/2$ we reduce exactness to a finite phase test, allowing arbitrary angles and positive probabilities. In $d=14$ the exact minimum is $M=20$, thus **21 bases** including the coordinate basis. The lower bound is computer assisted; the matching gate has an integer certificate.

The number 21 as an upper bound was reported in 2007. The lower bound concerns this gate family. We do not claim that unrestricted designs need 21 bases, or that every small design has a group structure.
