# Uniform random CRIM boards of a prescribed area

Companion preprint, 14 December 2026. See the [hook results](../proof.md) and [misère outcomes](../misere.md).
The area of a Ferrers board is its number of cells, not its perimeter.
All logarithms are natural unless a base is specified.

## 1. The losing proportion

**Theorem.** If λ is uniformly sampled from the p(n) partitions of n,
under either normal or misère CRIM
    Pr(λ loses) = 5/18 + O((log n)^2/sqrt(n)).
Conditioning on even perimeter changes the limit to 5/9 with the same
order of error. Under odd perimeter the probability is exactly zero.

This differs from uniform sampling of fixed even perimeter, for which
the losing proportion is exactly 5/8 from perimeter 8 onward (the [misère outcome note](../misere.md)).

### Durfee coordinates and parity mixing

Let d be the side of the Durfee square. The right and lower arms outside
the d×d square are encoded by their multiplicities μ_j of right-hand
columns of height j and ν_j of lower rows of width j, 1≤j≤d. For fixed d,
this is a bijection onto nonnegative integers satisfying
    n = d^2 + Σ_{j=1}^d j(μ_j+ν_j).
The perimeter parity is T = Σ_j(μ_j+ν_j) mod 2, since the perimeter
length is 2d plus the number of right columns and lower rows. For j<d,
ν_j is exactly the multiplicity of the part j in λ; μ_j is the
corresponding multiplicity in λ', the conjugate. This follows because
the top d rows have length at least d, and the first d columns have
height at least d.

Let M = floor(log_2(n)/2) and K=2M+2, and define the bit vector
    X = (μ_1 mod 2, …, μ_M mod 2, ν_1 mod 2, …, ν_M mod 2, T).
It can be defined arbitrarily on d≤K+1, since that event is negligible.
In fact the count with d≤K+1 is at most (K+2)(n+1)^{2K+2}, whereas
the Hardy–Ramanujan asymptotic has p(n) of exponential order in sqrt(n).
For an ordinary part multiplicity m_j, removing B copies of size j
gives the exact identity
    Pr(m_j<B) = 1 - p(n-Bj)/p(n).
The usual Hardy–Ramanujan estimate with relative error O(n^{-1/2})
implies that this is O((Bj+1)/sqrt(n)) uniformly for Bj=O((log n)^2).
Conjugation preserves the uniform distribution, so the same estimates
apply to μ_j and ν_j on the event d>j.

For any desired parity shift σ in (Z/2Z)^{2M+1}, add either zero or
one to each corresponding μ_j,ν_j for j≤M. Let W be the added area,
so 0≤W≤M(M+1). Make a compensating integral correction (a,b) to
μ_K,μ_{K+1} with K a+(K+1)b=−W. For example, choose b≡−W (mod K)
with |b|≤K/2, and put a=(−W−(K+1)b)/K. Both coordinates have size
O(M). Adding the zero-area correction (K+1,−K) changes a+b by one,
so it can impose the desired final perimeter parity shift as well.
The bound O(M) is uniform in σ. No other coordinates change.

On d>K+1 and μ_K,μ_{K+1} above a fixed constant times M, the
translation stays nonnegative and is injective, with d and area n
unchanged. Its domain omits mass O(M^2/sqrt(n)), uniformly in σ, by
the part-multiplicity bound. Extend the partial injection to a
permutation of the finite set of partitions of n by any bijection
on the two complements. Then X for a uniform λ and X shifted by σ
have a coupling disagreeing on at most O(M^2/sqrt(n)) of the mass.
Averaging over all σ proves that X is within O(M^2/sqrt(n)) of the
uniform distribution in total variation. Importantly, no sum over
individual parity-vector errors is taken.

### Computing the limit

Apart from O(M^2/sqrt(n)) of the diagrams, d>K+1, all multiplicities
ν_j for 1≤j≤2M are positive, and all μ_j for 1≤j≤M are positive.
Use the same elementary probability estimate summed over these indices.
Consequently the first M zero runs have length one both in the word
and in its transposed word; equivalently both boundary scores l,s
are governed through the first M pairs by the ν and μ parity bits.
There are at least 2M distinct row lengths. If both sequences of
parity bits have an even entry within the first M, then l,s≤M−1,
so the core is nonempty and D=l+s. Failure of this last event has
probability O(2^{−M}+M^2/sqrt(n)) by parity mixing.

For independent fair bits, the numbers L,S of initial ones independently
have Pr(L=j)=2^{−j−1}, j≥0. Truncating each at M alters their law by
at most 2·2^{−M}. They are asymptotically independent of T. Their signed
expectations are E((-1)^L)=E((-1)^S)=1/3. Thus
    Pr(L+S even) = [1+(1/3)^2]/2=5/9.
Both outcome rules on a nonempty core require T=0 and l+s even. This
proves 5/18 plus the stated error; also Pr(T=0)=1/2+O(M^2/sqrt(n)),
which proves the conditional assertion.

## 2. How rare are boards whose winner changes?

**Theorem.** Let E_n^+ count the partitions of n losing in normal play
but winning in misère play; let E_n^- count those winning in normal
play but losing in misère play. Separately for both sequences,
    log E_n^± = (π/sqrt(3) + o(1)) sqrt(n).
Consequently, for a uniform partition of n, each direction of outcome
change has probability
    exp(−[π(sqrt(2)−1)/sqrt(3) + o(1)] sqrt(n)).
These are logarithmic equivalents, not multiplicative equivalents.

### The counting identity

By the [misère outcome note](../misere.md), the outcomes disagree precisely on fully peelable words,
and the direction is determined by parity of the number of pairs k.
Such a word has a unique split into its maximal L-prefix of l pairs
and a suffix of t=k−l R-pairs, with the first R-pair not in L if t>0.
The prefix consists of rows of widths i=1,…,l, with multiplicities
2u_i+1. In the suffix the rows increase in width by increments
2v_j+1, j=1,…,t, where v_1≥1 if t>0, and the other v_j are
nonnegative. Its area is
    n = k(k+1)/2 + Σ_{i=1}^l 2i u_i + Σ_{j=1}^t 2(t-j+1)v_j.
The first term is the contribution of the baseline odd sizes, including
the offset lt in suffix widths. Hence the generating function marking
area by q and pair count by y is
    H(q,y) = Σ_{l,t≥0} y^(l+t) q^((l+t)(l+t+1)/2 + 2t)
                             / ((q²;q²)_l (q²;q²)_t),
where (q²;q²)_j=Π_{i=1}^j (1−q^{2i}). The zero-length factors are 1.
This identity is exact, not an asymptotic. The signed difference for
each area is generated by H(q,−1).

### Logarithmic saddle

Fix any residue e of k modulo 4, and denote by H_e(q) the restriction
to those pairs (l,t) with l+t≡e (mod 4). We show that as s→0+,
    log H_e(exp(−s)) ∼ C/s, C=π²/12,
independently of e. Put x=2sl, y=2st and
    G(x)=∫_0^x −log(1−exp(−v)) dv.
By the monotone integral bound for each denominator,
    log of summand ≤ s^{−1} [−(x+y)^2/8 + (G(x)+G(y))/2].
Both G' and −log(1−exp(−x)) decrease, so G is concave. Thus the
bracket is bounded by F(z)=−z²/2+G(z), z=(x+y)/2.
The maximum is at z=log 2, since F'(z)=−z−log(1−exp(−z)).
It equals π²/12: expanding the logarithm shows
G(z)=π²/6−Li_2(exp(−z)), and the identity
Li_2(1/2)=π²/12−(log 2)²/2 follows from the elementary dilogarithm
reflection identity (which follows by differentiation, fixing the
constant at an endpoint). In the range l+t≤A/s for fixed large A
there are O(s^{−2}) terms. Outside it the bound G≤π²/6 and the
Gaussian factor exp(−s(l+t)^2/2) give a tail exponentially smaller
than exp(C/s), taking A large enough. For the lower bound choose l,t
within O(1) of log(2)/(2s), adjusted to the prescribed residue; Riemann
sum convergence after multiplication by s gives the same bracket C
(the logarithmic singularity is integrable). This proves the claim.

For completeness, a short logarithmic Tauberian argument transfers
this to the cumulative count A_e(N). For nonnegative coefficients
a_n in H_e, we have A_e(N)≤exp(sN)H_e(exp(−s)), giving the upper
exponent 2sqrt(C) by taking s=sqrt(C/N). For the matching lower
bound, under the probability distribution proportional to a_n exp(−sn),
the mass outside the window [(C−ε)/s²,(C+ε)/s²] is exponentially
small in 1/s, for each fixed 0<ε<C. Indeed, for either side apply
Chernoff with an exponential tilt by exp(±δsn) for small fixed δ>0.
For the upper tail the logarithmic exponent is at most
    [C/(1−δ) − C − δ(C+ε)+o(1)]/s,
and for the lower tail it is at most
    [C/(1+δ) − C + δ(C−ε)+o(1)]/s.
Both coefficients are negative for sufficiently small δ. Taking
s=sqrt((C+ε)/N) shows A_e(N)≥(1−o(1))exp((C−ε)/s)H_e(exp(−s)).
Letting ε→0 gives log A_e(N)∼2sqrt(C N).

For a nonempty word the area parity is determined entirely by
k(k+1)/2, so it is fixed for each residue e. In the split above, add
any even area to a fixed nonempty pair family: when l>0 increase u_1;
otherwise increase v_t (t>0). This leaves l,t, the canonical split
and the residue unchanged and is injective for each fixed amount
added. Thus for N of the permitted parity, the coefficient at N
is at least (A_e(N)−1)/(N+1), subtracting a possible empty word.
This transfers the cumulative logarithmic equivalent to coefficients
in each residue of permitted area parity. For each parity of n
there is exactly one applicable even residue e and one applicable
odd residue e: e=0,3 for even n, and e=2,1 for odd n. These correspond
to E_n^+, E_n^- respectively (even k loses only in normal play).
Finally 2sqrt(C)=π/sqrt(3), and division by p(n) yields the asserted
probabilities.

## Reference and verification scope

- Original game: I. Bašić, E. Gottlieb, and M. Krnc, [arXiv:2606.16828v1](https://arxiv.org/abs/2606.16828v1), §§2–5.
- The normal classification was already proved by [Denyven, PR #17107](https://github.com/lefttosolve2/open-math-agents/pull/17107); the normal and misère recursions are both independently certified for all words by [the automaton certificate](../verify_outcome_automata.py).
- For p(n) we use the leading Hardy–Ramanujan asymptotic with its classical first-order relative error O(n^{-1/2}) (e.g. [Johansson, arXiv:1205.5991](https://arxiv.org/abs/1205.5991), §1.1, using the first term and the remainder of the Rademacher series). No uniform random partition limit theorem is assumed.
- Searches for random CRIM outcomes, parity counts, and the above area constants did not locate earlier claims of these results. Run verify_area.py for the independent q-series / exact partition-count comparison through area 37, with actual Ferrers mex calculations through area 24; see area-check.txt. This is a cross-check, not a proof of either asymptotic.
