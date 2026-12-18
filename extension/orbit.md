# A statement for projections

Take a unitary $T$ in complex dimension $nk$ and an orthogonal projection $P$ of rank $k$, with $n,k$ positive integers. Assume positive $w_t$ summing to one satisfy
$$
              \sum_{t=0}^{M-1}w_t T^t P T^{-t}=I/n.            \tag{1}
$$
We prove that if $M<3n/2$ then the projections have period $q$ and the weights fold uniformly as in Theorem A.

Write $P=F F^*$ for an isometry from $\mathbb C^k$. For each distinct eigenvalue $a$ of $T$ let $F_a$ be the corresponding row block. The diagonal blocks in (1) show
$$
 F_a F_a^*=I_a/n,\qquad
 E_a=n F_a^*F_a,\qquad \sum_a E_a=nI_k.
$$
Thus $E_a$ is a projection, of rank the multiplicity of $a$. Use $E_a=0$ off the spectrum. By the off-diagonal blocks, put
$$
 R=\{a/b:E_a E_b\ne0\},\qquad W(z)=\sum_{t=0}^{M-1}w_t z^t .
$$
We have $1\in R$, $R=R^{-1}$ and $W=0$ on $R\setminus\{1\}$, since $F_aF_b^*$ is nonzero exactly when $E_aE_b$ is. In particular $|R|\le M$.

An essential point is that $R$ need not a priori be the full ratio set of the eigenvalues. Some row blocks can have orthogonal initial spaces. We show that $R$ itself must be a group, using a weighted count and a separate estimate ruling out small cross terms.
