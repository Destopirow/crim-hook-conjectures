# Exact nimbers for bounded-row CRIM and a nonregular misère language

Companion preprint, 14 December 2026. The proofs here are separate from the [structural results](../proof.md) and [outcome formulas](../misere.md). In misère play we use the single-position mex label with value 1 at the empty board; we do not assert a formula for disjunctive sums.

## 1. Normal play: at most nine rows or columns, arbitrary other dimension

In the original paper, [Bašić, Gottlieb and Krnc, §5 Question 2](https://arxiv.org/html/2606.16828v1#S5)
ask for Sprague–Grundy values for partitions with few parts. [DannyExperiments,
Exact normal-play CRIM nimbers for partitions with at most four rows](https://github.com/DannyExperiments/crim-four-row-nimbers)
proves a threshold-4 parity reduction and a 1,296-entry lookup for at most
four rows or columns. The following extends the bounded-row result in normal
play rather than re-claiming its four-row case.

Let c_i count columns of height exactly i, 1≤i≤r, with zero padding.
A column deletion decrements one positive c_i. A deletion of row j
(counted from the top) leaves c_i for i<j−1 unchanged, merges c_{j−1}
with c_j in the (j−1)-coordinate, and shifts c_{j+1},c_{j+2},… down by one
coordinate. At j=1 the c_1 term is discarded instead. The legal row indices
are 1≤j≤h, h=max{i:c_i>0}; the empty board has h=0.

Define γ_T(u)=u if u<T, and T+((u−T) mod 2) otherwise. Extend it to
vectors by applying it separately. The checker proves, for arbitrary
width, **G(c)=G(γ_T(c))** at each of the following cutoffs:

| Maximum height r | Valid T | Number (T+2)^r of coarse states | Maximum normal nimber |
|---|---:|---:|---:|
| 4 (known) | 4 | 1,296 | 5 |
| 5 | 4 | 7,776 | 5 |
| 6 | 4 | 46,656 | 6 |
| 7 | 5 | 823,543 | 6 |
| 8 | 5 | 5,764,801 | 6 |
| 9 | 5 | 40,353,607 | 6 |

Transposition gives the same statements for a bound on the number of
columns. The board (7,6,5,2,2,1) attains 6. Threshold 4 already fails
at seven rows: (14,13,10,7,1,1,1) has value 5 while its threshold-4
reduction (12,11,8,5,1,1,1) has value 6. Both values here have been
computed independently by direct Ferrers mex, without compression.

### Why this finite proof covers every width

The checker builds a candidate g on the coarse grid 0≤c_i≤T+1,
starting with terminal 0 (normal) or 1 (misère) and applying mex with
all followers projected back to the same grid. Weighted area Σ i c_i
strictly decreases through every recursive call, because a move
decreases area and the projection never increases it.

The map γ_T is compatible with addition:
    γ_T(u+v)=γ_T(γ_T(u)+γ_T(v)).
If neither input is clipped this is immediate; otherwise both sums
are ≥T and have the same parity. Thus under all lifts of a coarse
vector, each projected row follower is identical. A positive
coarse column count different from T has the same projected
one-step decrement under every lift. A count equal to T has precisely
two possibilities: its lift is T, allowing projected decrement to
T−1, or is ≥T+2 with the same parity, allowing projected decrement
to T+1. These choices are independent across coordinates, and h
is unchanged.

On each coarse board, let P be the set of **possible** values in
any row follower or any of the possible column followers. Let F be
the set of lower follower values ensured across *every* lift:
include every row value, every stable column value, and a value
from an ambiguous column exactly when both alternatives have that
value. The checker tests that g∉P and that all values less than
g belong to F. Thus all possible simultaneous lifts have mex g.
Conversely if some v<g is absent from F, every ambiguous coordinate
allows a choice avoiding v, so a combination avoiding v exists.
This is an exact compact test, not a one-coordinate perturbation.

For independent cross-checking, the same executable has a separate
fine-grid check on 0≤c_i≤T+2. Indeed that interval contains a
representative of every possible pair of values (γ_T(c_i),γ_T(c_i−1))
of a positive coordinate. The representatives can be chosen
independently and row followers agree by addition-compatibility.
The natural terminal convention and induction on area then identify
the proved candidate with actual Grundy values. The reported r=8
case was checked by both routes; r=9 uses the symbolic check.

## 2. Misère: a diagonal that no finite coordinate compression can see

For a,b≥0, let B(f,a,b) be the five-row partition with column-height
counts (0,f,a,b,1) in increasing height order, where f=0,1,2,3.
For a,b≥6 and f=3, its **misère** Grundy value is
    2                  if b≤a+1 and a+b is even,
    4                  if b≤a+1 and a+b is odd,
    2                  if b≥a+2 and a+b is odd,
    3 + 2(a mod 2)     if b≥a+2 and a+b is even.
For example no uniform threshold T can preserve this value merely
by the independent parity reduction of each count: for large T,
γ_T maps (0,3,T−1,T+2,1) and (0,3,T−1,T,1) to the same vector,
but their values are 2 and 4. More strongly no finite summary of a
alone (even if b is kept exactly) can suffice: choose a<a' of the
same parity and with the same summary, and use b=a+3; the two
values are 2 and 4, since a'≥a+2.

**Corollary.** Neither the misère-nimber-2 language nor the
misère-nimber-4 language of canonical words is regular, even
restricted to positions of height exactly five. For a,b≥6 the word
of B(3,a,b) is
    01 0^b 1 0^a 1 00011.
Consider prefixes 01 0^b with b≥8 even. For any b_1<b_2 from this
infinite sequence choose the common suffix 1 0^{b_1−1} 1 00011;
the first resulting word has value 4, the second value 2. Thus the
prefixes belong to distinct Myhill–Nerode classes. This does not
contradict the regularity of the **zero** language in the [misère outcome note](../misere.md).

### Finite exact proof of the infinite diagonal

First, the checker verifies the misère analogue of the ≤4-row
reduction with cutoff 5 using the direct, uncompressed Ferrers
mex function to give the candidate small entries. It then verifies
unbounded validity on the finely projected grid 0…8 in four
coordinates. This has 6,561 states; preserving each coordinate's
cutoff-5 value and cutoff-5 decrement is enough by the preceding
argument. No external table is used.

For t≥1, define ρ_t(a,b) by storing the ordering of the two
numbers, reducing their minimum and absolute difference separately
by γ_t, and reconstituting the reduced pair. For instance if a≤b
it returns (γ_t(a),γ_t(a)+γ_t(b−a)); the reverse order is similar.
For f∈{0,1,2,3} take the **candidate** for B(f,a,b) to be the
direct misère value on the board B(f,ρ_6(a,b)). These are tiny
integer positions and are computed by exact mex without projection.

For verification reduce input pairs more finely by ρ_8.
It represents the existence of each legal decrement, and
preserves ρ_6(a,b) as well as ρ_6(a−1,b) and ρ_6(a,b−1) whenever
the latter moves are legal: min and gap each change by at most 1,
and γ_8 preserves γ_6 of the arguments and their ±1 neighbors.
A swap of ordering after a decrement can only occur at equal
or adjacent values, whose gap is kept exactly. Also γ_5 of each
individual coordinate is preserved, by compatibility with addition
applied to min+gap; consequently all projected ≤4-row followers
are preserved. The f-coordinate is kept exactly. Row moves
leave at most four rows and are therefore already proved reducible,
as does deleting the single height-5 column. The only other moves
decrement positive f,a or b and stay within the family. Thus the
mex check on each fine representative verifies the candidate
equation on **every** f,a,b. The script checks 760 such states.
Induction on area now proves the candidate. Finally the condition
a,b≥6, their two parities, and the inequality b≤a+1 are invariant
under ρ_6, so checking the small representative table gives the
displayed explicit formula.


## 3. Bounded number of distinct parts, with both dimensions unbounded

The number k of 0-run/1-run pairs is the number of distinct positive row
lengths. Unlike Section 1, imposing k≤k_0 need not bound either dimension.
There is a separate exact parity reduction:

| Rule | Pairs at most | Run cutoff T | Top coarse grid (T+1)^(2k) | Maximum value |
|---|---:|---:|---:|---:|
| Normal | 4 | 4 | 390,625 | 5 |
| Misère | 3 | 5 | 46,656 | 5 |

Here apply γ_T to every positive run length, for both symbols. Its effect
on the mex equation is certified by the same possible/forced method.
A move in a non-singleton run decrements it. A move in an interior
singleton removes its run and merges the two neighboring equal-symbol
runs; γ_T respects the merge by addition-compatibility. At either end,
a singleton deletion removes that end pair by trimming. For threshold
T≥2, the singleton status of every run is stable under lifts. Therefore
the only ambiguity is exactly the T−1 vs T+1 decrement of a run
whose reduction equals T. The compact proof checks all combinations,
and induction on length concludes, because a projected follower is
shorter as before.

The misère claim cannot extend even to four run pairs with any independent
finite summaries of the run lengths: the diagonal family of Section 2 has
exactly four pairs for a,b≥6. This distinguishes the **sharp boundary at
four pairs** from a failure of only a proposed numerical cutoff.

## Reproduce and interpret

Compile and run from a directory with these files:
    c++ -O3 -std=c++17 cutoff.cpp -o cutoff
    ./cutoff 5 4 0 symbolic
    ./cutoff 6 4 0 symbolic
    ./cutoff 7 5 0 symbolic
    ./cutoff 8 5 0 symbolic
    ./cutoff 9 5 0 symbolic
    ./cutoff 8 5 0
    python3 verify_misere_diagonal.py
    c++ -O3 -std=c++17 run_cutoff.cpp -o run_cutoff
    ./run_cutoff 4 4 0
    ./run_cutoff 3 5 1

The last argument “symbolic” activates the possible/forced check;
otherwise the finer finite grid is checked. Mode 0 is normal, mode
1 is misère. The displayed exact certificates use one local thread
and neither network access nor numerical approximation. The source
also permits deliberately failing checks, e.g. ./cutoff 7 4 0 symbolic.
The normal theorem above does not assert a uniform cutoff for all
row counts. The misère theorem is exact on the stated family, not a
classification of all five-row misère values. Staircase nimber
Conjectures 4–5 and Conway-pair Conjecture 6 of the original article
are not resolved here. An exploratory DFA search for normal nimber 1
was stopped after the 70-second cap; its candidates still had
counterexamples and it supplied no regularity conclusion.
