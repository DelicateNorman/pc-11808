# The last small-support cases

For any occupied coset of size $r\ge3$, let $X$ be its absolute sum at $\psi$. Then $\mathbb E X^2=r$ and $0\le X\le r$. Since
$$
 M_\psi\ge\max(1,X)\ge 1+(X^2-1)/(r+1),
$$
we get $\mathbb E M_\psi\ge2r/(r+1)\ge3/2$, contradicting (3)–(4).

So only singles and doubles occur, with at least one double. Every double has a generating difference. One such pair gives
$$
 \mathbb E M_\psi\ge \frac1t\sum_{j=0}^{t-1}F(j/t),
 \qquad F(x)=\max(1,2|\cos\pi x|).
$$
For $t\ge10$ the last average exceeds $\sqrt2$. Indeed $F(x)+\pi^2 x^2$ is convex, being a maximum of convex functions. The composite trapezoid rule bounds its integral from above. Subtract the exact quadratic correction and use periodicity of $F$ to get the lower bound
$$
 \int_0^1 F(x)\,dx-\frac{\pi^2}{6t^2}
 =\frac13+\frac{2\sqrt3}{\pi}-\frac{\pi^2}{6t^2}>\sqrt2
$$
(e.g. $\pi<22/7$, $\sqrt3>1.732$, $\sqrt2<1.415$).

For $t=6$ every generating difference is $\pm h$. If there are $ad$ doubles then $0<a<1/2$ and $E_\psi/d=1+2a\cos(2\pi j/6)$ at $\psi(h)=e^{2\pi ij/6}$. Hence
$$
 6d\,\mathbb E_\psi(M_\psi^2/E_\psi)=
 \frac4{1+2a}+\frac6{1+a}+\frac2{1-a}+\frac1{1-2a}>12 .
$$
The convex right side has negative slope at $3/16$ and positive at $1/5$. The tangents there, evaluated at $1/5$ give respectively $11090714512/922761125$ and $505/42$, both above 12. Use the first tangent to the left and the second to the right. All cases contradict (3).
