# The other reference probabilities

For $a<1$, $QF$ maps between equal-dimensional spaces as a scaled unitary, so $F^*QF=((1-a)/b)I_k$. Take
$$
     L=(I-aQ)^{-1/2},\qquad B=\sqrt{b/(d+1)}\, L F .
$$
We have
$$
 B^*B=\frac b{d+1}\left(I_k+\frac a{1-a}F^*QF\right)=I_k .
$$
Conjugating (2) after subtracting $aQ$ by $L$ gives (1) on the full $(d+1)k$-dimensional space with $P=BB^*$. By page 2 every multiplicity of $T$ is at most $k$. Its eigenvalue one already occurs on the $k$-dimensional diagonal space, so $D$ must have distinct eigenvalues.

In both cases the period condition is exactly invariance of the traceless diagonal algebra in basis $U$ under $T^q$, since $L$ commutes with $T$ and is invertible. Adjoin the identity: the minimal projections of the resulting algebra are precisely the column projectors. Thus invariance means a permutation of the rays.

For $a<1$, $QF$ is injective, and $QT^q F=QF$, so the action on that algebra is pointwise trivial. Its translates span the traceless space by (2) and invertibility of $I-aQ$. Thus $D^q$ is scalar. For $a=1$ every column has full support. Any cycle length $s$ of the permutation gives a column fixed projectively by $D^{qs}$, forcing this diagonal matrix to be scalar. Therefore all cycles have the same length dividing $d$. This proves A.

For $d=2$, take the reference with probability $1/3$, the ordinary Fourier basis as seed and $D=\operatorname{diag}(1,z)$ with $z^2=x$ from page 4 with $k'=1$. The two off-diagonal eigenvalues have ratio $x$ up to inversion, and $FF^*$ has both diagonal entries $1/2$ there. Thus the same three conditional weights work without a period at equality.
