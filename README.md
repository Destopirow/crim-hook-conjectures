# Three hook conjectures for CRIM on integer partitions

We derive **Conjectures 7, 8, and 9** of Bašić, Gottlieb, and Krnc, [*CRIM: A Natural Game on Integer Partitions*, §5.1](https://arxiv.org/html/2606.16828v1#S5.SS1), from an existing boundary-word criterion. CRIM is the normal-play game in which a move deletes any row or column of a Young diagram; empty rows or columns are discarded. A position is losing if the player to move cannot win with optimal play.

- **C7:** A defined meld of any finite number of losing thick hooks is losing.
- **C8:** A losing ordinary hook stacked around any losing partition stays losing whenever the stack is defined.
- **C9:** A parity self-conjugate partition is winning exactly when it is a stack of odd self-conjugate hooks ending in the one-square board. The one-square board itself is included.

[Preprint PDF](paper.pdf) · [Proof and scope](proof.md) · [Two padding characterizations, Q5–Q6](padding.md) · [中文结果](README.zh.md) · [Independent finite diagnostics](check_diagrams.py)

## Existing work and new scope

The all-position boundary-word score is due to the contributor Denyven. In Lean it is [`q5`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/arxiv-2606.16828.lean#L839-L842); see the [public proof submission](https://github.com/lefttosolve2/open-math-agents/pull/17107). We supply the three partition-family derivations and the padding characterizations, not a new proof of that general result, nor a characterization of all Sprague–Grundy values. The original authors' thick-hook and ordinary-hook formulas are also prior work. The preprint is AI-assisted with an independent mathematical and finite computational check, not peer-reviewed; no exhaustive priority claim is made.

`python3 -B check_diagrams.py` uses the standard library and evaluates the game directly on Young diagrams, not via the word criterion. This checks examples and boundary cases, not the infinite statements.

Keywords: CRIM; Column-Row Impartial Merge; integer partitions; Young diagrams; Bašić Gottlieb Krnc; arXiv:2606.16828; Conjectures 7, 8, 9; thick hooks; hook stacks; parity self-conjugacy; normal-play impartial games.
