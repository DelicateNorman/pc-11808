# Exhaustion in dimension fourteen

The table shows normalized capacity survivors and the maximum pair-sum occupancy among their buckets, as distributed across the lists.
$$
\begin{array}{c|r|rrr|r}
 q&\text{survivors}& 2&3&4&\text{contradictions}\\\hline
 15,16,17&0&0&0&0&0\\
 18&97&28&69&0&97\\
 19&7894&1862&5813&219&7894
\end{array}
$$
Every survivor has a verified integer contradiction, using at most eight equations per certificate. This proves B with the original Fourier result.

**Search 1.** Starting from $(0,1)$, gaps.cpp appends pairs in block order $1,\ldots,6$. It stores masks for displacements with occupancy at least one and at least two. For a proposed block $k$ and previous label $b$ at block $i$, a full residue $s$ for shift $k-i$ forbids $b+s$. Intersect the allowed mask with its cyclic shift by $-r$ to place $(x,x+r)$. Insert both orientations against all earlier labels one gap at a time, discarding any third insertion. The only extra filters are the distance and reflection rules of page 10.

**Search 2.** The program independent.cpp instead orders blocks as $0,1,4,2,6,3,5$. It uses ordinary integer counters on just shifts $1,2,3$, identifying the reversed orientation by negating the label difference. It tries unordered pairs of remaining residues and orients by the smaller distance. Every counter change is undone before the next trial. The two output lists agree as sets without duplicates, not just in size.

For a positive control at $q=20$ we fixed the first five blocks of a known gate and recovered the same unique capacity completion in both programs. The completion passes both phase tests. See the guide and check_output.txt for reproduction.
