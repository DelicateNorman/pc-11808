# Independent test with directed differences

For a second check, modular.py constructs equations from pairs of coincident directed differences at shifts $1,2,3$. The two corresponding row quotients must be orthogonal. Thus their binary-coordinate phases must be opposite. This gives a system
$$
                         A\theta=b\bmod2
$$
with integral coefficients, each row of $A$ a sum of two unit rows minus two unit rows and $b$ integral. The following explains why a bounded modulus suffices despite the continuous parameters.

Let $r$ be the rank of $A$. Its rows sum to zero across the columns, so $r\le6$. Suppose a real solution exists and fix the corresponding integral lift $A\theta=b+2z$. A nonsingular $r$-minor gives another solution of this same lifted system, setting all variables outside the chosen columns to zero and solving the selected rows. The remaining equations follow by consistency. By Cramer's rule a common denominator is the absolute determinant $D$ of the minor (take one at rank zero). Hadamard's inequality gives
$$
                    1\le D\le(\sqrt8)^r\le512 .
$$
Multiply by the odd part of $D$, which does not change the right side modulo two. Thus some solution has denominator dividing 512. In particular $Ax=512b\bmod1024$ must be solvable.

In each column the program selects a nonzero entry of smallest 2-adic valuation. Multiply its row by an odd unit to obtain pivot $2^e$ and clear the column in all other rows. Retain $1024/2^e$ times the pivot equation on the other variables: this is precisely divisibility of its residual by $2^e$, necessary and sufficient to solve for the removed variable. Zero columns require no condition. This again rules out all 7991 lists.
