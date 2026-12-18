# The missing difference

Here $|A|=d$ and $|C|=d+1$. Each nonzero-shift difference list has sum zero and omits precisely one element, therefore always the same one,
$$
                         t=\sum_{y\in C} y .
$$
By pairing inverses and summing the elementary two-subgroup, $t$ is zero unless $C$ has a unique involution, in which case $t$ is that involution.

If $t=0$ no difference vanishes, so $f$ is injective. This is the circular Costas case. [Rubio and Torres, Proposition 22 and Theorems 23–24](https://arxiv.org/abs/2210.16661v1) give the prime-power necessity via Jungnickel and de Resmini. For the stronger classification, [Low and Schmidt, Corollary 3(a)](https://arxiv.org/abs/2611.20974v1) identifies $A$ with the multiplicative group of the field of order $d+1$, $C$ with its additive group, and $f$ up to translation with the inclusion. Only the prime-power necessity is needed for PC-11808.

**Suppose $t\ne0$.** Write $d=2m-1$ and let $n_y$ count preimages under $f$. The $m$ pairs $\{y,y+t\}$ contain at most one occupied location each. As each nonzero shift now realizes zero once,
$$
 \sum n_y=2m-1,\qquad
 \sum n_y(n_y-1)=2m-2,\qquad
 \sum n_y^2=4m-3 .
$$
Among $m$ nonnegative integer slots of sum $2m-1$, the smallest sum of squares is exactly $4m-3$, attained only with one single and $m-1$ doubles (smooth any pair differing by at least two). Translate the output so the single lies at zero. Let $D$ be the indicator of the occupied set. Then $n=2D-\delta_0$ and $D(y+t)=1-D(y)$.
