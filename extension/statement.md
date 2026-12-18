# Exact short measurement orbits

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Supplement to [#3041](https://github.com/OpenRSI-Foundation/physics-commons/issues/3041)

For the weighted projective 2-design problem [PC-11808](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11808), take an arbitrary orthonormal basis $U$ in dimension $d\ge2$. Measure in $D^t U$ for $0\le t<M$ with positive probabilities, where $D$ is unitary. Optionally also measure in a fixed eigenbasis of $D$ with probability $p$. Write $p=0$ if omitted. No periodicity or equal sampling is assumed.

**Theorem A.** Exactness forces $p\le1/(d+1)$. Put
$$
 n=\begin{cases}
 d & p=1/(d+1),\\
 d+1 & p<1/(d+1).
 \end{cases}
$$
If $M<3n/2$, the bases in the orbit have a least positive period $q$ up to column phases and permutations, $n\le q\le M$. The orbit probabilities, conditional on using the orbit, sum to $1/q$ in each residue class modulo $q$. If $p$ is below the cap, $D$ has simple spectrum and $D^q$ is scalar. At the cap $U$ is flat in the reference basis and $D^{qd}$ is scalar. The threshold cannot be made inclusive in general.

**Theorem B.** In dimension 14 take $U$ in either six-parameter Fourier family specified on page 7, in the reference basis. Each such seed needs **at least 21 settings** including the reference. Optimizing over the seed in either family, 21 settings suffice. This extends the [undeformed Fourier result](https://github.com/DelicateNorman/pc-11808/blob/14eb5c75bde7fb429ebc3d137cdcc02f5108d2c7/proof.pdf). The exclusion is computer assisted. We do not settle the unrestricted minimum.

For related cyclic measurements see [González Avella et al.](https://arxiv.org/abs/2404.18847v4). Our short-orbit theorem uses a projection argument valid beyond measurement bases.
