# Top and bottom padding in CRIM (Questions 5–6)

This note applies the existing boundary-word criterion in [proof.md](proof.md) to the two padding operations discussed in §5.1 of the CRIM paper. Keep its definitions: k positive run pairs (a_i,b_i), eligible left prefix of length L, eligible right suffix of length R, and even word length plus an even min(k,L+R) for a loss.

## Add two additional copies of the longest row

For a nonempty board, the paper replaces λ by the board with two additional copies of its top row. In the word this increases only b_k by two. It leaves L and the word-length parity unchanged, but the final pair is now right-ineligible, since its second run has length at least three. The padded board is therefore losing **exactly when the original word length and L are both even**.

Consequently an originally losing partition remains losing exactly when L is even (Question 5). Conversely, among boards whose padded version is losing, the original is losing if and only if min(k,L+R) is even (Question 6). The operation as posed has no largest row to duplicate when the original board is empty.

## Add two rows of length one

If a₁=1, increase b₁ by two. The word-length parity and L are unchanged. The right suffix remains unchanged except if every old pair was right-eligible. In that case the old first pair had b₁=1, becomes ineligible and the right suffix decreases from k to k−1.

If a₁>1, replace the first pair by (1,2), (a₁−1,b₁). The new left prefix has length zero. Count the right-eligible old pairs at the end, stopping before the old first pair; write t for that count. If t<k−1, the new right suffix is t. Otherwise the new right suffix is t+1 if a₁ is even and b₁=1, and t otherwise. The new first pair (1,2) cannot extend the suffix. Word-length parity is unchanged. Use the criterion with the resulting values to decide the outcome. Starting from the empty board gives two rows of length one, a winning diagram.
