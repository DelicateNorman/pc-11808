# A large subgroup from overlaps

On the circle define
$$
        f(r)=\frac1{nk}\sum_b\operatorname{tr}(E_b E_{rb}).
$$
The traces are squared Frobenius norms of products of projections. Thus $f$ is nonnegative with support $R$, $f(r^{-1})=f(r)$, $0\le f\le1$, $f(1)=1$, and $\sum_r f(r)=n$ by the projection sum.

If $r/s\notin R$, then $E_{rb}$ and $E_{sb}$ are orthogonal for every $b$. Adding them before pairing with $E_b$ gives
$$
                     f(r)+f(s)\le1.
$$
For $0<u<1$ write $A_u=\{r:f(r)>u\}$. Both $A_u$ and $A_{1-u}$ contain one, are symmetric under inversion and satisfy
$$
 A_u/A_{1-u}\subset R,\qquad
 \int_0^1\big(|A_u|+|A_{1-u}|\big)\,du=2n .
$$
Choose $u$ with the sum at least $2n$. Let $S=A_u/A_{1-u}$ and $H=\{r:rS=S\}$. This stabilizer is finite since $1\in S$.

By [Kneser's addition theorem (DeVos, Theorem 1)](https://arxiv.org/abs/1303.3539v1), in this abelian group
$$
                 |S|\ge |A_u|+|A_{1-u}|-|H|.
$$
Hence $|H|\ge2n-|S|>n/2$ and $S$ consists of fewer than three cosets of $H$. If it consisted of two, one would be $H$ and the other would be its own inverse by symmetry of $S$. Their union would be a subgroup, contradicting that its stabilizer is just $H$. Consequently $S=H$ and $|H|\ge n$.
