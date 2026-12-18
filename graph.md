# Transversality on the character side

We now have $B=\{(x,b(x)):x\in K\}$. For $\eta\in\widehat H$ let $r_\eta$ be the Fourier support size on $K$ of
$$
                   v_\eta(x)=\eta(b(x)).
$$
The sum of the $r_\eta$ is $L$. A support of size one implies a constant times a character. Ratios of values have orders dividing both $d$ and $d+1$ in this case, so that character must be trivial.

The $\eta$ giving constant functions form a subgroup, say of size $s$. Support sizes are constant on each of its cosets. If any $r_\eta\ge3$, we have
$$
                 L\ge s+2(d+1-s)+s=2(d+1),
$$
impossible. Hence only sizes one and two occur.

In the second case $v_\eta=a\chi+b\chi'$ with both coefficients nonzero and distinct characters. Its constant modulus forces $\chi'/\chi$ to have order two: the real part of $\overline a b\,\chi'/\chi$ is constant, and a line meets a circle in at most two points. On the kernel of $\chi'/\chi$ the ratios to the value at zero again have orders dividing both group sizes. Thus $\chi$ is trivial there, and $v_\eta$ is constant on each of the two cosets. Their values cannot be opposite: $d$ is even and $d+1$ is odd. Consequently
$$
                 \widehat{1_B}(0,\eta)\ne0
                        \qquad(\eta\in\widehat H).
$$
By row orthogonality no two members of $S$ have the same $\widehat K$ coordinate. We have proved
$$
 S=\{(x,f(x)):x\in A\},\qquad A=\widehat K,\quad C=\widehat H.
$$
Its Sidon condition says that for each $0\ne u\in A$ the function $x\mapsto f(x+u)-f(x)$ is injective into $C$. This does **not** immediately imply that $f$ is injective.
