# From measurements to phase sums

For any basis in (1), test against the sum of the squares $P_{aj}^{\otimes 2}$ of its own projectors, using the trace inner product. Its contribution before multiplying by its probability is $d$, and any other basis contributes at least one by Cauchy–Schwarz on each row of squared overlaps. The total is $2d/(d+1)$. Thus $p_a\le1/(d+1)$.

Simultaneously diagonalize the commuting unitaries in I. The orbit has a common vector of coordinate moduli. As it contains an orthonormal basis, row normalization forces every modulus to be $1/\sqrt d$. Denote the remaining basis by $V$ and its probability by $p$. At coordinate $i$, (1) gives
$$
 \frac2{d+1}=\frac{1-p}{d}+p\sum_j |V_{ij}|^4\le\frac{1-p}{d}+p .
$$
This forces equality and $p=1/(d+1)$. Thus $V$ is the coordinate basis up to permutations and phases. In II these same equations fix its probability as well.

Write the other vectors as $d^{-1/2}(z_i)_i$ and condition their probabilities on not choosing the coordinate basis. Then (1) is equivalent to
$$
 \mathbb E\, z_i z_j\overline{z_k z_l}=0
 \quad\text{if }\{\!\{i,j\}\!\}\ne\{\!\{k,l\}\!\},                 \tag{2}
$$
where pairs are unordered with repetitions. Indeed the matched entries give $1/(d+1)$ from the flat part and the coordinate basis supplies another $1/(d+1)$ when all indices agree. We call (2) a phase design.

A common diagonal rotation changes no vanishing tests. In I remove the initial phases and normalize the first coordinate to one. The resulting phase vectors constitute a finite abelian group $G$ under componentwise multiplication: they are the image of the group of diagonal unitaries modulo the global phase.
