# Normalizing the dimension-14 search

Assume $M<20$ in dimension 14. The Fourier group is cyclic (14 is squarefree). We have $14\le q\le19$, with 14 excluded on page 10. Include 15 in the computation as a check. Using indices $0,\ldots,13$, write
$$
 z_i=\exp(2\pi i a_i/(14q)),\qquad a_i=c_0 i+14 y_i
$$
with integer $c_0$ and $y_i$ modulo $q$. For a fixed positive shift modulo 14 the 14 differences of the $a_i$ must be distinct modulo $14q$. Equivalently require 182 distinct ordered difference **pairs**, retaining the displacement label even when $(c_0,14)>1$:
$$
                (j-i\bmod14,\ a_j-a_i\bmod 14q).
$$

Set $c=\gcd(c_0,14,q)$, either one or two. The consecutive differences have the form $c_0+14u$ for fourteen distinct residues $u$ modulo $q$, including the wrap. At least one, $w$, satisfies $\gcd(w,q)=c$. Indeed among all $q$ residues, the maximum number failing this test over $0\le c_0<14$ is respectively $7,8,1,6,1$ for $q=15,\ldots,19$ (count by divisibility or check all residues).

Rotate the indices to put this step first, subtract the initial label and denote the resulting labels by $a'_i$, so $a'_0=0,\ a'_1=w$. Take a unit $v$ modulo $q$ with $vw=c\bmod q$, possible by equality of gcds and the Chinese remainder theorem. Replace the labels by
$$
                     b_i=v(a'_i-iw)+ic.
$$
These have first two labels $0,c$ and are $ic$ modulo 14. In comparing two gaps of equal displacement, the linear correction changes their difference by a multiple of $14q$; the old difference is a multiple of 14 so multiplication by $v$ preserves the test in both directions. Thus we may set $c_0=c$ and $y_0=y_1=0$.
