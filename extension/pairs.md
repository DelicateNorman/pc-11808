# A capacity bound on pairs

Use $a_{ji}$ for row $(i,j)$, stored in slot $2j+i$. For distinct rows $(i,j),(i',j')$ assign the displacement
$$
                (j-j',\,a_{ji}-a_{j'i'})\in\mathbb Z_7\times\mathbb Z_q .
$$
At each fixed displacement the ordered row quotients of $U$ must be mutually orthogonal. Indeed in the inner product of two such quotients the gate ratio in (4) is one, and two distinct ordered off-diagonal pairs give different multisets there. Up to normalization these row quotients are
$$
        \omega^{(j-j')v}
           \big((-1)^{i-i'}t_j/t_{j'}\big)^u .
$$
For nonzero first component the span at each displacement has dimension at most two. At zero first component page 9 already requires multiplicity at most one.

Here is the normalization for exhaustive enumeration. A pair in block $j$ has a unique orientation $(x,x+r)$ modulo $q$ with $1\le r<q/2$. Swapping the two labels is allowed by flipping $t_j$ and relabeling $i$. The seven distances $r$ are distinct. At least one is a unit modulo $q$: among all possible distances for $q=15,\ldots,19$, respectively $3,3,0,5,0$ are nonunits. Multiply all labels by a unit and translate, putting this pair at $(0,1)$. Such relabeling preserves exactly the coincidences of pair sums relevant to (4), since we have uniform weights modulo $q$.

An affine permutation of $j$ moves the chosen block to position zero and the block of least remaining distance to position one. It preserves the seed family by column reindexing and phases. The second distance is at most $\lfloor(q-1)/2\rfloor-5$ since five larger ones remain. Reflection $x\mapsto1-x$ followed by reorientation fixes the first pair, so we retain the smaller of the second starting label and its reflected value (including equality).
