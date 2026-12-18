# From bases to projections

Work in coordinates diagonalizing $D$ in the prescribed reference basis, or any eigenbasis if none is used. In the complex space of traceless matrices with Hilbert–Schmidt inner product, use
$$
 T(X)=DXD^*,\qquad
 Q=\text{projection onto the traceless diagonal matrices}.
$$
Let $F(v)=U\operatorname{diag}(v)U^*$ for $\sum v_i=0$. This is an isometry with domain dimension $k=d-1$. Put $a=(d+1)p$, $b=d+1-a$ and let the conditional gate weights be $w_t$.

The design criterion for basis probabilities $p_j$ and column projectors $P_{jl}$ is
$$
 \sum_{j,l}p_j P_{jl}^{\otimes2}=(I+\mathrm{Swap})/(d+1).
$$
Testing against $X^*\otimes Y$ for traceless matrices gives
$$
       a Q + b\sum_t w_t T^t F F^* T^{-t}=I .                 \tag{2}
$$
Indeed summing diagonal entries against one another is the inner product after diagonal projection in the given basis. The identity-coordinate tests are automatic, so (2) also suffices. In particular $a\le1$. Compress with $Q$, which $T$ fixes pointwise:
$$
               Q F F^* Q = ((1-a)/b) Q .
$$
For $a=1$ we get $QF=0$, i.e. all columns of $U$ have flat coordinate moduli by subtracting their uniform diagonal. Conversely flat moduli force $a=1$. Restricting (2) to the off-diagonal space of dimension $dk$ gives (1) with $P=FF^*$ and $n=d$.
