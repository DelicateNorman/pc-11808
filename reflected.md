# Ruling out noninjective maps above five

Use convolution on $C$, with $\widetilde n(y)=n(-y)$. Counting all ordered pairs by their input difference gives
$$
 n*\widetilde n=d\delta_0+(d-1)({\bf1}-\delta_t).
$$
At $y\notin\{0,t\}$, substitute $2D-\delta_0$ and reduce modulo four:
$$
                   D(y)+D(-y)\equiv m-1\pmod2 .
$$
For the $m$ characters $\chi$ with $\chi(t)=-1$ we have $|\widehat n(\chi)|^2=4m-3$. On this half of the dual, inversion gives for any function $v$
$$
 \sum_{\chi(t)=-1}\overline{\chi(y)}\,\widehat v(\chi)
                =m(v(y)-v(y+t)).                                \tag{5}
$$

If $m$ is odd, $D$ is even, so the indicated transforms of $n$ are $\pm\sqrt{4m-3}$. At $y=0$ equation (5) makes $m$ an integer multiple of that square root. Thus $4m-3$ divides $m^2$, hence also $9$ by reducing $(4m)^2$. This gives $m\le3$.

If $m$ is even, $D+\widetilde D={\bf1}+\delta_0-\delta_t$. Hence $\operatorname{Re}\widehat D=1$ on this half, and $\widehat{D-\delta_0}=\pm i\sqrt{m-1}$. Apply (5) to $D-\delta_0$ at any occupied $y\ne0$. Dividing by $i\sqrt{m-1}$ gives a sum of signed roots of unity, an algebraic integer. Its square $-m^2/(m-1)$ is rational, hence integral. Thus $m=2$.

This proves I. Both exceptions really occur: on cyclic groups of orders $d$ and $d+1$ take the output lists $(0,1,1)$ and $(0,1,0,2,2)$ for $d=3,5$. The second is the example in [Roy and Scott, before Lemma 4.1](https://arxiv.org/abs/quant-ph/0703025v2).
