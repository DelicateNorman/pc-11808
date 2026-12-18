# Reducing the gate for U

Assume there is a design with $M<20$ and seed $U$. We have $M<3\cdot14/2$, so A gives $14\le q\le19$, uniform folded weights, and $D^q$ permuting the columns up to phases.

Take the ratio of the two rows at fixed $j$ in a column $(u,v)$. Its sign $(-1)^u$ determines the column half. Hence $z_{1j}^q/z_{0j}^q$ is a constant sign: the permutation preserves both halves or exchanges them.

If it exchanges them, applying $D^q$ to one column in each half yields, with unit constants and exponents possibly different,
$$
         z_{0j}^q=A t_j\omega^{bj}
                    =A' t_j^{-1}\omega^{b'j}.
$$
Thus $t_j^2$ is a constant times a character. Since two is invertible modulo seven we have $t_j=A''(-1)^{s_j}\omega^{cj}$. Absorb the constant by column phases, shift $v$ by $cu$ and relabel $i$ by $i+s_j$. This is the excluded Fourier case.

If the halves are preserved then $z_{ij}^q=A\omega^{bj}$. At fixed $j$, consider the two ordered row quotients of $U$ between $(1,j)$ and $(0,j)$. Both, apart from scaling, are the column function $(-1)^u$, independent of $j$. Therefore all fourteen gate ratios
$$
              z_{1j}/z_{0j},\quad z_{0j}/z_{1j}
                         \qquad(0\le j<7)
$$
are distinct: two equal ones would violate (4) after moving the denominators across. They are $q$th roots occurring in inverse pairs, with neither one nor minus one possible. This rules out $q=14$.

For $15\le q\le19$, remove a scalar and a character of $j$ from the gate to set $z_{ij}^q=1$, since seven is coprime to $q$. This only rephases and permutes columns in each measurement. Write $z_{ij}=e^{2\pi i a_{ji}/q}$.
