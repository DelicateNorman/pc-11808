# No remaining ratios

We know $H\subset R$. If there is a nonzero product $E_a E_b$ with $a/b\notin H$, choose one with largest operator norm $c>0$ among such pairs. In
$$
                n E_a E_b=\sum_x E_a E_x E_b
$$
every nonzero summand has $a/x\in R\setminus H$ or $x/b\in R\setminus H$. Thus at most $2(|R|-|H|)$ terms occur. Each has norm at most $c$ by grouping the offending pair and using that the remaining projection is contractive. We get
$$
                nc\le2(|R|-|H|)c<nc,
$$
impossible. So $R=H$, the group of $q$th roots for some $n\le q\le M$. The vanishing of $W$ and finite Fourier inversion give $1/q$ total probability per residue. Conversely this folding suffices once the diagonal block conditions and the ratio condition hold. The least period is exactly $q$: $T^s P T^{-s}=P$ precisely when $r^s=1$ for every $r\in R$.

**The strict boundary.** Let $n=2k'$ and use a rank-one projector onto the normalized all-ones vector. Take $T$ diagonal with eigenvalues the $k'$th roots of unity and their translate by an infinite-order unit scalar $x$ with $\operatorname{Re}(x^{k'})<0$. As weight polynomial use the following product divided by its value at one:
$$
 (1+z+\cdots+z^{k'-1})
 \big(1-2\operatorname{Re}(x^{k'}) z^{k'}+z^{2k'}\big).
$$
All $3k'$ coefficients are positive. The polynomial kills every nonidentity ratio, so (1) holds with $M=3n/2$ but no period exists. Page 6 gives a measurement example as well.
