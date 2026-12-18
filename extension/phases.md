# Two six-parameter families

Let $j,v\in\mathbb Z_7$, $i,u\in\mathbb Z_2$, and $\omega=e^{2\pi i/7}$. We allow either matrix
$$
\begin{aligned}
 U_{ij,uv}&=14^{-1/2}(-1)^{iu}\omega^{jv}t_j^u,\\
 V_{ij,uv}&=14^{-1/2}(-1)^{iu}\omega^{jv}t_v^i
\end{aligned}                                                   \tag{3}
$$
with arbitrary unit phases $t_0,\ldots,t_6$. A common phase on the parameters is immaterial. These are transpose forms of the Fourier families; compare [Tadej and Życzkowski, §5.14.1, (184)–(185)](https://arxiv.org/abs/quant-ph/0512154v2). We allow row and column permutations and phase multipliers throughout. Row permutations relabel the diagonal gate and reference basis; row phases commute with the gate. Column operations do not change a measurement. Unitarity follows by summing first in $v$ for $U$, then using transposition for $V$.

Both are flat, so the reference probability must be $1/15$. We show that $M<20$ is impossible. Both families include $F_2\otimes F_7$, a Fourier basis of order 14, so the [explicit 20-power construction](https://github.com/DelicateNorman/pc-11808/blob/14eb5c75bde7fb429ebc3d137cdcc02f5108d2c7/check.md) suffices for equality.

Write $z_r$ for the gate entry at row $r$ and $H$ for either seed. For unequal multisets $\{r,s\}$ and $\{a,b\}$, with repetitions allowed, exactness requires
$$
 W(z_r z_s/(z_a z_b))
       \sum_c H_{rc}H_{sc}\overline{H_{ac}H_{bc}}=0 .             \tag{4}
$$
The reference contributes zero here and the matched entries hold by flatness and the fixed probabilities. Thus (4) suffices too.
