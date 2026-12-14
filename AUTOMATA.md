# An exact all-length automaton certificate

The normal and misère losing languages of CRIM are regular in the usual Ferrers boundary-word encoding. This standalone Python certificate verifies both outcome formulas as finite-state invariants. It does not enumerate words up to a fixed length or assume that a finite sample extrapolates.

The formula automaton keeps the current zero- and one-run types (not started, singleton, positive even, or odd at least three), the length and pair-count parities, the eligible prefix and suffix parities, and two flags. These flags track whether every pair so far has been left-eligible and whether all pairs are covered by the eligible prefix and suffix. Acceptance of the empty word follows the relevant play convention. As in the mathematical proofs, noncanonical words are rejected.

In the product certificate, a separate reader for a word that results from deletion ignores leading ones and stores its most recent complete prefix ending in a one. Any final zeros are therefore ignored. A subset construction tracks exactly all choices of one deleted symbol, as the original word is scanned left to right. The finite reachable-state check compares the formula's answer on the original word to the outcome recursion computed from all these options. Since each actual move shortens the canonical word, agreeing with the recursion proves the formula for all board sizes. The terminal empty board is handled separately under each convention.

```sh
python3 -B verify_outcome_automata.py
```

It uses only the Python standard library, should not be run with `-O`, and does not rely on a SAT solver. [Recorded output](automata-checks.txt): normal 18 and misère 16 DFA states, with 383 and 357 reachable states in the proof products, respectively. This check is not a Lean development. The normal outcome formula was established earlier by Denyven; this is an additional independent way to verify it. The misère formula and its counting consequence are in [the companion note](misere.md).
