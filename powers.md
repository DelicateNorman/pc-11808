# Consecutive powers of a diagonal gate

Let $A$ now be any finite abelian group of size $d$. The coordinate basis is supplemented by the columns
$$
 U_l(x,\chi)=d^{-1/2}z_x^l\chi(x),\qquad
 |z_x|=1,\quad 0\le l<M,\quad \chi\in\widehat A .
$$
A common starting power can be removed by a diagonal rotation. Conditioned on the Fourier part let the positive probabilities be $w_l$ of sum one. Define
$$
 P(T)=\sum_{l=0}^{M-1}w_l T^l,\qquad
 R_h(x)=z_{x+h}/z_x\quad(0\ne h\in A).
$$
Character averaging in (2) eliminates all pairs with different sums in $A$. Pairs with equal sums can be written $(x+h,y)$ versus $(x,y+h)$, harmless exactly when $x=y$ or $h=0$. Thus the remaining conditions are precisely
$$
                  P(R_h(x)/R_h(y))=0
              \quad(h\ne0,\ x\ne y).                           \tag{6}
$$
Since $P(1)=1$, each range $X_h=R_h(A)$ has $d$ elements. All ratio sets $X_h/X_h$ lie in one common set of at most $M$ points: the roots of $P$ together with one.

**Small ratio sets.** Suppose $M<3d/2$. For $X=X_h$ and any $s=x/y\in X/X$, the sets $X/x$ and $X/y$ overlap in more than $d/2$ points by counting in $X/X$. Thus $|X\cap sX|>d/2$. For $s,t\in X/X$, $sX$ and $tX$ must then meet, so $s/t\in X/X$. Hence each ratio set is a finite subgroup. Two distinct such subgroups have union of size at least $3d/2$: their intersection is proper in at least one. Therefore all are the same group of $q$th roots, $d\le q\le M$.
