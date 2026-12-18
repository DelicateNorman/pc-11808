# Checks, limits and reproducibility

**What depends on enumeration.** The projection and measurement theorems are analytic. The minimum in dimension 14 uses the [earlier Fourier proof and searches](https://github.com/DelicateNorman/pc-11808/tree/14eb5c75bde7fb429ebc3d137cdcc02f5108d2c7) for the $V$ reduction and the exchange case of $U$. It also uses the new integer exhaustion on pages 9–12 in the preserving case. Both are needed; neither enumerates all complex Hadamard matrices.

**A direct positive control.** At $q=20$ take the ordered list
$$
 (0,1;\ 1,3;\ 0,8;\ 12,18;\ 7,12;\ 0,4;\ 18,5)
$$
and $t_j=(-1)^{b_j}$ with $b=(1,0,0,0,0,1,1)$. A short check is to form the fourteen triples
$$
              (i+b_j\bmod2,\ j,\ a_{ji}) .
$$
Their 182 ordered nonzero differences in $\mathbb Z_2\times\mathbb Z_7\times\mathbb Z_{20}$ are all distinct. Indeed control.py checks that count directly. Character averaging then gives the required fourth moments with the same probabilities as the earlier explicit gate. This control uses a Fourier-equivalent seed and supplies no upper claim for a given deformation.

**Further safeguards.** The two candidate files are compared exactly as integer tuples. The checks include a deliberate invalid certificate for every rejected candidate: doubling all multipliers preserves zero left side but makes the right side even. The second obstruction test uses the directed orientation and modular arithmetic rather than the reported integral multipliers. For the positive run the drivers set the new order and hold five blocks fixed without changing the recursion or the update of occupancy counters.

All programs run with standard Python 3 and a C++17 compiler. The research record describes an earlier incomplete collision filter, its failing input and the repair. We give no lower bound of 21 for general weighted bases.
