# Proofs of CRIM Conjectures 7–9

## Boundary words and the existing score theorem

For a partition λ, read the rows from bottom to top. Before the next row, write as many zeros as the increase in row width (start at width zero), then append a one for that row. A nonempty word is uniquely
`0^a1^b` concatenated over successive positive run pairs (a,b). The empty board has the empty word. The number of zeros is the width; the number of ones is the height. Deleting a row or column is deleting its one or zero, respectively, followed by discarding leading ones and trailing zeros. This follows by tracing the increasing row widths; the trimming removes precisely zero-length rows or empty columns. Thus the diagram game and the canonical word game have the same options as sets.

For k run pairs, define L as the number of consecutive left pairs with a=1 and b odd, and R as the number of consecutive right pairs with b=1 and a odd. The existing theorem of Denyven [`q5`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/arxiv-2606.16828.lean#L839-L842) states that a position is losing exactly when its word length and
`s = min(k, L+R)` are both even. This applies to all positive run pairs, and the empty word is losing. One can also recover the score criterion from the already-proved conjecture that an odd rank cannot lose: among moves from an even-length word, the even-length followers delete just one eligible end pair, which lowers s by one. The other followers are odd and winning. If s=0 no even follower exists, so induction gives the score criterion. The word length is width plus height, which is congruent modulo two to the rank width minus height.

## Conjecture 7: meld

The diagram meld μ⋄λ adds the width of μ to each row of λ and places these rows above μ. Accordingly its word is the concatenation of the two boundary words, in the order μ then λ. A thick hook of height r, width c, top arm thickness a and left leg thickness b has word
`0^b 1^(r−a) 0^(c−b) 1^a`. With a,b both at least two, neither end is eligible. If one inner run is empty, merging adjacent runs retains this end obstruction (the rectangular shape has width and height at least two). A losing thick hook also has even word length. Concatenating any finite list keeps the first and last ends blocked and adds even lengths. The score criterion gives a losing meld. An empty factor is the identity.

## Conjecture 8: stack

Let Γ_(r,c) be a losing ordinary hook and let ν be any losing partition fitting into it. A nonempty losing hook has r,c at least two and r+c even, by the original paper's hook formula; a one-row or one-column hook is winning. If ν is empty the stack is just the original hook. Otherwise let h,w be its height and width, and set L₀=r−1−h and R₀=c−1−w. These nonnegative integers measure the remaining leg and arm and have the same parity, since both r+c and h+w are even. The boundary word of the stack is
`0 1^L₀ word(ν) 0^R₀ 1`. Its length is r+c.

If L₀,R₀ are both even, neither end can be trimmed by a length-preserving-parity move. For a zero gap the adjacent like symbols merge to give an outer run of length at least two; for a positive even gap its parity blocks the trim. So the score is zero. If both are odd, one eligible pair is added at each end. If ν has k run pairs and prefix/suffix counts L,R, then the new score is min(k+2,L+R+2)=s(ν)+2, which is even. The stack is losing in both cases.

## Conjecture 9: parity self-conjugacy

Compare the i-th row length and i-th column height modulo two, padding each sequence by zero. A nonempty parity self-conjugate diagram has width and height of the same parity, so its word length is even. With this convention the differences between the first two row lengths and between the first two column heights have the same parity. An even-length follower from deleting a row is possible precisely when the longest row is unique and its difference from the second is odd; it is then obtained by deleting that row. The dual column condition is the same with columns in place of rows. Thus either both end pairs are eligible or neither is.

If neither is eligible, the position loses by the score criterion. If both are eligible and the board is not a single square cell, it has at least two run pairs. Removing the first and last pairs is the same as removing the top row and leftmost column and discarding the empty remainders. This can be seen by deleting their two letters from opposite ends of the boundary word and then trimming at both ends. It decreases the score by two, so the new inner board has the same outcome. For the exceptional one-cell board the single pair belongs to both ends and the score is one; the position wins. The empty board loses.

Whenever both ends are eligible, the diagram has square support. Otherwise, if the width exceeds the height, the rightmost column has height one, since the longest row is unique, but the row at the index of that column has width zero, contradicting parity self-conjugacy. The transposed argument handles the opposite inequality. Deleting the top row and leftmost column in this square support preserves parity self-conjugacy: it subtracts one on both sequences at the same shifted positive indices and leaves zeros outside. The outcome can therefore be found by removing pairs of eligible ends until reaching the one-cell board (winning), the empty board, or a nonempty board with blocked ends (losing).

Let d be the square side before such a peeling step, and let e be the width of the inner board, zero if empty. Eligibility says d−(e+1) is odd, so d≡e mod 2. If peeling reaches the one-cell board, every removed outside hook consequently has odd, equal width and height; reversing the steps is precisely the stack of odd self-conjugate hooks from the paper. Conversely, for a defined stack of those hooks and [1], every adjacent pair of nested odd widths has even difference, so the row and column gaps that control peeling are odd at every outer layer. It peels back to [1] and wins. This proves both directions; it makes no claim about exact Grundy values of winning positions.
