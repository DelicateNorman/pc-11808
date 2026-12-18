# The finite phase test

By (6) the weights folded modulo $q$ have all nonconstant Fourier coefficients zero, so every residue has total probability $1/q$. Also $R_h(x)^q$ is independent of $x$ for every $h$. Normalize $z_0=1$. Then $z_x^q$ is a character $\chi_0(x)$, because the ratio identity also holds at $x=0$. Thus the search is finite: choose $\chi_0$ and one $q$th root at each coordinate. Keep exactly the choices giving distinct $R_h(x)$ at every nonzero $h$. Conversely their ratios are nontrivial $q$th roots when $x\ne y$, so uniform folded weights suffice.

The powers at distance $q$ merely permute columns. At any smaller positive distance $r$, equality of bases up to phases and permutations would imply $z_x^r$ is a character (look at the trivial column). Then $X_h$ lies in a coset of the $r$th roots and its ratio subgroup has order at most $r$, a contradiction. Hence the distinct Fourier basis count is $q$.

Two useful exclusions follow.

* If $q=d$, the $R_h$ values exhaust the roots of $T^d-\chi_0(h)$. Their product is both one by telescoping and $(-1)^{d-1}\chi_0(h)$. For even $d>2$ no character equals $-1$ everywhere off zero.
* If $q=d+1$, $z_x^q$ can be removed by dividing $z_x$ by a character whose $q$th power is $\chi_0$, since $(d,q)=1$. This does not change the bases. Write the remaining gates as $e^{2\pi i f(x)/q}$. Injectivity of each $R_h$ gives the missing-difference setting on pages 7–8 with $C$ cyclic. For $d>5$ this forces $d+1$ to be prime, since the additive group of a finite field is cyclic only over its prime field.

This leaves open $q=d$ for general odd $d$ in the present argument. No exclusion of a complete set of general mutually unbiased bases is implied.
