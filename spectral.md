# One basis puts a cap on Fourier support

Let $G=K\times H$ where $|K|=d$, $|H|=d+1$, using the coprime decomposition. Each coordinate is a character of $G$. The $d$ characters form a set $S\subset\widehat G$, written additively. They are distinct, and all $d(d-1)$ ordered nonzero differences are distinct: otherwise a forbidden product in (2) is identically one. This is the Sidon condition. Conversely it suffices for (2) with uniform weights, by character orthogonality.

Let $B\subset G$ index any orthonormal basis in the design. Since a square matrix with orthonormal columns has orthonormal rows,
$$
 \sum_{b\in B}\gamma(b)=0\qquad
       (0\ne\gamma\in S-S).
$$
Consequently for the unnormalized Fourier transform (using positive characters) we have
$$
  L:=|\operatorname{supp}\widehat{1_B}|\le d(d+1)-d(d-1)=2d.    \tag{3}
$$
Also $\sum_{\gamma\in S}\gamma(b-b')=0$ for distinct $b,b'\in B$. Our next goal is to show that $S$ projects bijectively to $\widehat K$. We do not assume that $B$ is a subgroup.

We use two elementary facts about roots of unity. A vanishing nonempty sum of $t$th roots has length at least the least prime divisor of $t>1$. If $t$ is a prime power its length is divisible by that prime. To see both, split $t=p^a m$, $p$ its least prime, $(p,m)=1$. Group the terms by powers of a primitive $p^a$th root, with coefficients sums of $m$th roots. Its minimal polynomial over the $m$th cyclotomic field is $\Phi_{p^a}$ by multiplicativity of the cyclotomic degrees. Thus the $p$ coefficients in each class modulo $p^{a-1}$ coincide. Either some such block is nonzero, or apply induction to a nonempty vanishing coefficient. For $m=1$ the coefficients are just counts.
