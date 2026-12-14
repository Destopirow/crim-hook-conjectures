# Misère CRIM: complete outcomes and exact perimeter counts

Companion preprint, 14 December 2026. Unlike the normal classification, the results below use the convention that the player with no legal move **wins**. A misère P-position means a loss for the player about to move. No assertions about disjunctive sums in misère play are needed.

## Setup and result

Take the Ferrers boundary word with successive positive zero–one run pairs (a₁,b₁), …, (aₖ,bₖ), as in [the structural note](proof.md); the empty board is the empty word. A move deletes one character and trims leading ones and trailing zeros. Set:

- L = {(1,b) : b odd}, R = {(a,1) : a odd}.
- l = maximal length of a prefix of pairs in L; s = maximal length of a suffix of pairs in R; D=min(k,l+s).
- The core consists of the pairs outside those two eligible end runs. Call a word **fully peelable** when its core is empty, equivalently D=k. This includes the empty word.

**Misère outcome theorem.** Every odd-length word is winning. An even-length word with a nonempty core is losing iff D is even. An even-length fully peelable word is losing iff k is odd.

For comparison, the earlier normal-play criterion of [Denyven, PR #17107, lemma q5](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/arxiv-2606.16828.lean#L839-L842) says that a word loses iff its length and D are even. Thus normal and misère outcomes disagree on precisely the fully peelable words, not on any word with a nonempty core. This does not determine all Grundy numbers or all Conway pairs.

## Proof: even-length words

The only moves preserving the parity of word length remove a first L-pair or a last R-pair. Indeed an untrimmed character deletion loses one letter. Trimming can occur only by deleting the sole zero in the first zero-run or the sole one in the last one-run, and then removes that entire boundary pair. It preserves parity exactly when the total length of the pair is even.

If the core is nonempty, every parity-preserving move removes one covered pair, leaving the same nonempty core and reducing D by one. If the core is empty, every such move leaves it empty and reduces k=D by one. Whenever D>0 at least one such move exists. If D=0 and the word is nonempty and even, every move goes to odd length. These observations imply the claimed rule for even words by induction on length *provided* every odd-length word has a move to an even word of the stated losing kind. The terminal word has k=D=0 and wins, as claimed.

## Proof: an even losing follower of every odd-length word

The following is an adaptation of the odd-word strategy in [the normal-play proof synopsis](https://github.com/lefttosolve2/open-math-agents/pull/17107). The changes are that we track whether a follower is fully peelable, and reverse the required score in that case.

At least one pair has odd total length. It belongs to neither L nor R, so the core is nonempty and D=l+s. Transposing the partition reverses the order of pairs and swaps entries, preserving scores and legal moves.

**Case 1: D is even.** Choose a pair of odd total in the core.

1. If both entries are at least 2, decrement its odd entry (which is at least 3). The pair still has both entries ≥2, so it remains in the core, the score is unchanged and the resulting length is even.
2. Otherwise, after transposition if necessary, the chosen pair is (a,1) with a≥2 even. Let A be the sequence before this pair, B the sequence after it. If B is not all R-eligible, delete the pair's only 1, merging its zeros with the zeros of the following pair. The merged pair remains L-ineligible because its zero count is at least 3. Adding an even number to a zero count preserves R-eligibility, so the rightmost R-blocker at or beyond that following pair remains an R-blocker. The core is nonempty and D is unchanged. The move deletes one character.
3. Suppose instead that B is all R-eligible, so it has exactly s pairs. Write t for the R-suffix length of A. On deleting the sole 1 of (a,1), either that terminal pair disappears (if B is empty), or it merges with the first pair of B, which remains R-eligible. The left count is unchanged, the new right count is s+t, and the new pair count is k−1. The resulting score is d_1=min(k−1,l+s+t). The length is even, as the move removes either one character or the odd total a+1. Alternatively decrement a to a−1. The right count becomes s+t+1 and the pair count stays k. If the left count increases, A was wholly L-eligible, in which case l+s+t+1 is already ≥k. Hence the second score is d_2=min(k,l+s+t+1)=d_1+1. This alternative also has even length. The two followers are either both fully peelable or both not fully peelable, since d_1=k−1 iff d_2=k. In the first situation choose the odd score; otherwise choose the even score.

**Case 2: D is odd.** By transposition take l>0 and look at the last pair (1,b) in the L-prefix. The next pair is the first pair (a,d) in the nonempty core.

1. If b>1, delete a 1 from (1,b). Its second entry becomes even and ≥2, so it now blocks both ends. The L count decreases by one, the R count is unchanged, the length becomes even, and the core is nonempty. The score is D−1, even.
2. If b=1, delete that sole 1, merging into (a,d) to obtain (a+1,d). The L count drops by one. If there is a later pair in the core, the last such pair is an unaffected R-blocker; the result still has a nonempty core and score D−1. If (a,d) is the sole core pair and the merger is R-ineligible, the same conclusion holds. In the remaining case the old sole core pair becomes R-eligible, so all pairs in the follower are covered. Originally k=D+1 was even, and the new pair count k−1 is odd. This is the losing choice for an even fully peelable follower. In all branches this move removes one character.

All odd words thus admit the required move, completing the induction.

## Exact normal and misère counts

Let N(x) and M(x) enumerate, respectively, normal and misère losing shapes by perimeter (zeros plus ones). For u=x² they are
    N(x)=(1−4u+2u²+3u³−4u⁴)/(1−4u),
    M(x)=(u−u²−2u³)/(1−4u).
In particular N−M=1−x²−x⁴+x⁶, and for every n≥4 the number of losing partitions of perimeter 2n is 10·4^{n−3} under either convention, exactly 5/8 of all such partitions. No odd-perimeter shape loses in either convention. For n=0,1,2,3 the respective normal counts are 1,0,2,11 and misère counts are 0,1,3,10.

Here is a generating-function derivation. Use a variable x for word length and y for pair count. Put P(x)=x²/(1−x)² for an arbitrary positive pair, F(x)=x²/(1−x²) for L or R pairs, and I(x)=x² for the single pair (1,1) in their intersection. A fully peelable word has the unique decomposition: a maximal L-prefix, followed either by nothing or by one pair in R\L followed by arbitrary R-pairs. The corresponding generating function is
    H(x,y) = 1/(1−y F) · [1+y(F−I)/(1−y F)] = (1−y I)/(1−y F)².
All these words have even length. The excess of normal over misère losing positions on this class is H(x,−1)=(1+x²)(1−x²)². Elsewhere the outcomes agree.

For a nonempty core, the first pair is not in L and the last is not in R, so its unmarked generating function is
    C(x)=P−2F+I+(P−F)²/(1−P).
The first three terms account for a one-pair core. Prepending any number l of L-pairs and appending any number s of R-pairs is a unique reconstruction because the core's end pairs block further peels. The even-length projection of the core is [C(x)+C(−x)]/2; the even-score projection for the two ends is [(1−F)^(−2)+(1+F)^(−2)]/2. Multiply these projections and add [H(x,1)+H(x,−1)]/2 for the fully peelable, normal-losing contribution. Simplification gives N above. The misère result follows by subtraction.

## Reproduction and prior work

Run `python3 -B check_misere.py` for direct normal and misère outcome checks on every diagram of perimeter at most 16, independent of the word-formula proof. The program also checks the generating-function decomposition via exact power series. These are regression tests, not bounds on the scope of the theorems.

The underlying game and normal/misère conventions are from [Bašić–Gottlieb–Krnc, arXiv:2606.16828v1](https://arxiv.org/html/2606.16828v1), notably §2.3 and §4. Their prior computations of Conway pairs for hooks and rectangles have restricted families. The normal result q5 above is credited as known; its odd-word argument supplies the case structure adapted here. Searches for CRIM, misère, boundary word, complete outcomes and exact perimeter counting did not locate a prior general misère outcome result. This is not an exhaustive priority claim. The more specific nimber conjectures for staircases and the Conway-pair conjecture 6 remain separate.
