# An explicit gate attaining 21 bases

In dimension 14 use $q=20,\ c=2$ and
$$
 y=(0,0,1,0,7,18,2,0,12,14,4,10,15,9).
$$
With $\zeta=e^{2\pi i/280}$, choose the coordinate basis with probability $1/15$. For each $0\le t<20$ use the following matrix with probability $7/150$:
$$
               U_t(j,l)=14^{-1/2}\zeta^{(14y_j+2j)t+20jl}.
$$
The probabilities add to one. The matrices are a diagonal unitary times the Fourier matrix. The witness is small enough for a direct hand-coded check:

~~~python
for h in range(1, 14):
    labels = {(y[(i+h)%14] - y[i] - 2*((i+h)//14)) % 20
              for i in range(14)}
    assert len(labels) == 14
~~~

This verifies (6) since every off-diagonal ratio at fixed $h$ is a nontrivial twentieth root and the conditional weights are uniform. Together with the exclusion it proves II. The gate need not itself have order 20: its twentieth power acts as a column permutation.

**Independent test.** [moment.py](moment.py) checks the 196 column inner products of the common Fourier factor and all $14^4$ entries of (1). Multiply by 15. Each flat column contributes a phase times $1/280$, each coordinate column contributes one to its all-equal entry. For each entry sum the 280 terms as a polynomial in $\zeta$ with integer coefficients, subtract the expected constant after clearing denominators and divide by the cyclotomic polynomial $\Phi_{280}$ of degree 96. All remainders vanish. The test rejects a changed label, omission or reversal of the linear phase, a redistribution between two gate applications and a change in the reference probability.
