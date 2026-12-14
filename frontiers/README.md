# Further exact and asymptotic results for CRIM

Two companion notes to the [CRIM hook and outcome proofs](../README.md). These do not settle all of Bašić–Gottlieb–Krnc's open questions.

- [Uniform random boards of area n](AREA.md): the losing probability tends to **5/18** under either convention, with error O(log²(n)/√n). Conditional on even perimeter it tends to 5/9. Boards whose winner changes upon switching conventions are exponentially rare in √n; the paper gives the sharp logarithmic rate in each direction. This is sampling by **area**, not “uniform at fixed perimeter,” where 5/8 is exact from even perimeter 8.
- [Exact Grundy labels and a nonregular misère language](NIMBERS.md): arbitrary-width normal-play values for **all boards of at most nine rows** (or, by transpose, at most nine columns), with maximum value 6. The same finite-parity technique also covers at most four boundary run pairs in normal play and at most three in misère play. At exactly five rows and four run pairs, both misère label 2 and label 4 already define nonregular languages. Under misère the number used here is the recursively defined single-board mex label with terminal value 1; no rule for disjunctive sums is asserted.

## Independent replay

```sh
g++ -O3 -std=c++17 verify_quotients.cc -o verify_quotients
./verify_quotients rows 9 5 0
./verify_quotients rows 6 4 0
./verify_quotients rows 4 5 1
./verify_quotients runs 4 4 0
./verify_quotients runs 3 5 1
python3 -B verify_diagonal_independent.py
python3 -B verify_area_independent.py
```

The C++ verifier uses one thread and approximately 41 MB of value-table memory for the largest check. Its bottom-up recurrence and direct index arithmetic are independent of the reference program's recursive memoization. The two Python replays use the standard library. The diagonal verifier operates on actual Young-diagram followers and checks all reduced representatives, not an arbitrary size cutoff. The area checker independently generates coefficients of the analytic identity on small areas; the all-area bounds are proved in the note.

The earlier arbitrary-width four-row normal-play classification is credited, not claimed here as new. The normal all-outcome result also predates these notes. We did not locate the larger bounded-row classification, the nonregular-language diagonal, or the area distribution in our scoped prior-work check; this is not an exhaustive claim of priority. AI-assisted, independently verified, unrefereed.
