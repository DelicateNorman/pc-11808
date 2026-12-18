# A Fourier coefficient suffices for V

In (4) let $\delta$ be the sum of the two binary row indices on the left minus the sum on the right, as an integer. Let $h$ be the corresponding difference for the $\mathbb Z_7$ indices. For $H=V$ the seed factor, apart from normalization, is
$$
           (1+(-1)^\delta)\sum_{v=0}^6\omega^{hv}t_v^\delta .
$$
Odd $\delta$ never matters; $\delta=0$ is independent of the parameters. For $\delta=2$ take any $h_0$ for which the displayed coefficient is nonzero. Such a coefficient exists by Fourier inversion. For $\delta=-2$ the coefficient at $-h_0$ is then nonzero too.

Replace $t_v$ by $\omega^{cv}$ with $2c=-h_0\bmod7$. Wherever the replacement seed factor is nonzero, the old one was nonzero. Thus the same gates and weights satisfy (4) for the replacement, which is just Fourier by $j\mapsto j+ci$ in row $(i,j)$. The [original minimum theorem, pp. 9–13](https://github.com/DelicateNorman/pc-11808/blob/14eb5c75bde7fb429ebc3d137cdcc02f5108d2c7/proof.pdf) excludes $M<20$.

This transfer works equally for any odd second cyclic factor and even for arbitrary sampling times with the corresponding weight polynomial: the point is the invertibility of two and the single pair of nonzero even exponents.

In the $U$ orientation the deformation is indexed by the rows instead, and this shortcut is not automatic. We will reduce the gate first and handle the remaining continuous phases by integer equations.
