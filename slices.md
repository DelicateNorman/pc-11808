# Excluding repeated first coordinates

Suppose two points of $B$ agree on $K$. Choose a nonzero such difference $h\in H$ of least order $t$, and put $U=\langle h\rangle$. Column orthogonality gives a vanishing sum of $d$ roots of order dividing $t$. As $(d,t)=1$, $t$ cannot be a prime power. Thus $t=6$ or $t\ge10$.

In each coset of $U$ the points of $B$ have pairwise differences generating $U$, by minimality. Their indices along $h$ are distinct modulo the least prime $p$ dividing $t$. Each occupied coset contains at most $p$ points, and at least one contains fewer, since $p\nmid d$.

For $\psi\in\widehat U$, take the sums of $\psi$ over the points in each coset after subtracting a coset representative. Write $M_\psi$ for the largest absolute sum and $E_\psi$ for the sum of squared moduli. The preceding roots-of-unity test gives $E_\psi>0$ for every $\psi$. Also $\mathbb E_\psi E_\psi=d$ by orthogonality. Here all character averages are uniform.

Let $N=|G|/t$. Extend $\psi$ to $G$ (characters of a subgroup of a finite abelian group extend, by adjoining one generator at a time and taking a root). The $N$ Fourier coefficients of $1_B$ above $\psi$ are the Fourier transform on $G/U$ of these coset sums times unit phases from the representatives. If $L_\psi$ of them are nonzero, inversion, Cauchy–Schwarz and Parseval give
$$
 M_\psi^2\le (L_\psi/N) E_\psi,\qquad
 \frac{L}{|G|}\ge\mathbb E_\psi\frac{M_\psi^2}{E_\psi}
      \ge\frac{(\mathbb E_\psi M_\psi)^2}{d}.                    \tag{4}
$$
If there is no singleton coset among those occupied, each transform input has support at most $d/2$. The middle expression is then at least $2/d$, contradicting (3). Hence $M_\psi\ge1$ always.
