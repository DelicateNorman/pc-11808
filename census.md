# Two exhaustive searches

Extend a valid prefix by $y_k=x$. In [differences.cpp](differences.cpp) the bucket for displacement $h$ stores old gap labels
$$
   y_j-y_i-c{\bf1}_{j<i}\pmod q,\qquad j-i=h\pmod {14}.
$$
For each $i<k$ forbid $x-y_i$ in bucket $k-i$; the reverse comparison is equivalent. Two new forward gaps cannot have the same displacement, nor can two new reverse gaps. A new forward and reverse can meet only for $i+j=2k-14$, where we exclude $2x=y_i+y_j-c\bmod q$, including $i=j$. This is exactly the bit-mask recursion.

Independently [sums.cpp](sums.cpp) demands distinct unordered pair sums, repetitions included, an equivalent condition by moving terms across an equality of pairs. For indices $i,j$ the bucket is $(i+j)\bmod14$ and the value is $y_i+y_j+c\lfloor(i+j)/14\rfloor\bmod q$. The $k+1$ new sums have different buckets. Test each against the old bucket, including the separate diagonal $2x$ with its carry.

The searches agree at every length. Here are the final three columns; [full counts](check_output.txt) in check_output.txt start at length two. No prefix is pruned using an estimate.

$$
\begin{array}{cc|rrr}
 q & c & 12 & 13 & 14\\\hline
 15&1&392&0&0\\
 16&1&10516&48&0\\
 16&2&3386&14&0\\
 17&1&74915&93&0\\
 18&1&890755&1975&0\\
 18&2&360594&592&0\\
 19&1&3644516&18515&0
\end{array}
$$
Hence $M\ge20$. Only this finite exclusion in II requires the two searches.
