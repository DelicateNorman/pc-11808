# Integer certificates for continuous phases

Write $t_j=e^{i\pi\theta_j}$, so angles are taken modulo two. For every **unordered** pair of slots $(r,s)$ including $r=s$, let $j(r)=\lfloor r/2\rfloor$, $a_r$ denote the label stored at that slot, and assign the sum bucket
$$
                  (j(r)+j(s)\bmod7,\ a_r+a_s\bmod q).
$$
For any two different pairs $(r,s),(k,l)$ in one bucket, the gate factor equals one and the $v$ sum contributes seven. Cancellation between $u=0$ and $u=1$ in (4) requires
$$
 \theta_{j(r)}+\theta_{j(s)}-\theta_{j(k)}-\theta_{j(l)}
           =1+r+s+k+l\pmod2 .                                 \tag{5}
$$
Compare **every** two pairs, even within a larger bucket. Three pairs in one bucket are already impossible: their last two components after removing the common $v$ character would require three orthogonal nonzero vectors in dimension two. Equivalently the three equations telescope to $0=1\bmod2$ after orienting them cyclically.

An integral combination of rows of (5) with seven zero left coefficients and odd right side excludes the list for all real angles. The program collisions.py constructs such a combination by integer row reduction. It carries the coefficients of the input equations and then recomputes their linear combination on the original rows. Only that final zero/odd check is needed for soundness; no claim about completeness of a numerical equation solver is involved.

For example the list
$$
        (0,1;\ 6,8;\ 15,1;\ 16,0;\ 15,0;\ 17,4;\ 9,17)
$$
at $q=19$ obeys the gap capacities but has pairs $(0,0),(4,11),(7,9)$ in the same sum bucket. Comparing only against $(0,0)$ would lose the last condition.
