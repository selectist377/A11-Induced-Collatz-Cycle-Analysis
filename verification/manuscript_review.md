# Independent mathematical consistency review

Review date: 6 December 2026. This is a read-only mathematical/internal-consistency review, not a compilation, layout, or manuscript-editing pass.

## Version and conclusion

Reviewed source: [main_en.tex](../paper/main_en.tex), 924 lines, SHA-256:

```text
810e41b20dd181785d3c2ae742fdb8058442da91209cd6a48d31e42fbfe099f3
```

This hash was obtained twice during the review. The author subsequently began addressing the minor findings; a later targeted read already showed the strictness correction described below. **This report certifies neither the final source hash nor all subsequent edits. A diff review against the reviewed revision remains outstanding.** Line references below identify the reviewed 924-line version.

No blocking mathematical defect was found within the scope examined. The central exclusion arguments are internally consistent with their declared computational inputs. Two local exposition/correctness repairs were reported to the coordinating agent; neither changes a theorem or a numerical exclusion. The report does not independently certify the large historical enumerations.

## Findings requiring, or already receiving, local correction

1. **Low severity: define the ternary-free odd part before its use in the memory argument.** The successor statement uses `h_{i+1}`, and the memory theorem sets `R_* = sum log_2 h_i`, before the explicit factorization `z_i = 2^{ell_i+1} 3^{a_i} h_i` appears later. At that point the earlier odd part is called `q_i`. Add `h_i = q_i/3^{a_i}` beside the memory-section notation, or give the factorization there. Without this definition the aggregate identity is less self-contained, although the intended quantity and proof are recoverable. Relevant locations: [successor and memory notation](../paper/main_en.tex#L285), [aggregate quantity](../paper/main_en.tex#L323), and [later factorization](../paper/main_en.tex#L575).

2. **Low severity: allow zero exceptional edges in the aggregate comparison.** The reviewed version wrote `R_* >= n_S log_2 23 > d_0 n_S`. The last strict comparison fails when `n_S = 0`; replace it by `>=`, with strictness only when `n_S > 0`. Only nonnegativity is needed by the proof. A later targeted read showed precisely this correction, but the final revised version has not received a complete diff review. Relevant location: [aggregate proof](../paper/main_en.tex#L347).

Two optional clarifications were also relayed. In the one-exception theorem, say explicitly that each table row has `d_0 < 3q`, hence `D = d_0 p + t < 3(qp+t) = 3Q`; this makes clear that the Laurent substitution does not depend on assuming an integer cycle. In the modular-system display, write “there exists y with My congruent to J modulo m” on the left, since the equivalence is a solvability statement. Neither is a missing mathematical obstruction. See the [Laurent application](../paper/main_en.tex#L670) and [modular solvability display](../paper/main_en.tex#L715).

## Substantive checks

### Complete returns, ordinary minima, and domains

The definitions distinguish complete A11 returns from ordinary odd steps and shortcut local minima. The relation `m_lit = sum r_i >= p` is consistent with one shortcut descent segment for each A01 bridge state. A literature exclusion in the parameter `m_lit` cannot simply be relabeled as the same exclusion in `p`; the manuscript expressly avoids that claim.

The affine recurrence, common reduced denominator under rotation, and exact ordinary exponent realization are consistent. The positive ordinary closure numerator supplies positivity of the unshifted rational states, which does not follow from positivity of the shifted coordinates alone. The binary exactness and minimum ternary valuation argument correctly use that the closure denominator is coprime to 6.

The integer-specific growth and saturation arguments use the lattice step `z'-z in 4Z`; they are not silently extended to rational states. The displayed rational counterexample correctly illustrates the failure of that extension. The finite-prefix construction chooses a congruence depending on the requested prefix length and does not assert an infinite increasing integer orbit.

### Laurent substitution and complete certificate coverage

The substitution was checked against [Laurent's original text preserved in the historical archive](../artifacts/A11_extension4_bundle_v2.zip) (member `a11-cycle-study-20261205/extension4/literature_sources/laurent_2008.txt`, line 142): Corollary 2 and Table 1 permit `alpha_1=3`, `alpha_2=2`, field degree 1, `A_1=3`, `A_2=e`, and the table pair `(10,25.2)`. Thus `b'=Q+D/log(3)`. The hypotheses give `D<3Q`, hence `b'<4Q`, and `25.2 log(3)<28` gives the stated strict relaxed lower bound. No coprimality assumption on `(D,Q)` or externally imposed positive gap threshold is introduced.

The Farey argument covers unreduced integer pairs. Adjacent denominator conditions rule out an intermediate rational with denominator at most the interval endpoint, and the determinant basis yields the required one-sided linear-form lower bound. The infinite-tail argument uses a positive endpoint margin and a derivative bound, so it covers the whole tail rather than sampled points.

The saved finite counts agree with the manuscript:

| Height input | P | Intervals | Verified-height successes | Sharp-height successes | Failures |
|---|---:|---:|---:|---:|---:|
| 2^32 | 26 | 43 | 38 | 5 | 0 |
| 2^32 | 27 | 43 | 37 | 5 | 1 |
| 2^71 | 81 | 98 | 93 | 5 | 0 |
| 2^71 | 82 | 99 | 93 | 5 | 1 |

In particular, the P=27 accounting is **37 height + 5 sharp + 1 failure**, not 38 successful height witnesses. The four rows total 283 intervals. A failed certificate witness is not presented as a cycle.

### Successor compensation and the new shift

The exceptional case, its exact bridge `(2,2)`, and its successor odd part at least 23 support the one-memory-bit recurrence. The exclusion of smaller successor odd parts uses actual positive integers and is appropriately restricted to integer returns. The corrected recurrence retains the loss term `-(lambda-1)^2 e_i`; it does not assert a universally smaller uncorrected one-edge coefficient.

The rational shift `391/125` is supported by the displayed exact power comparison. The sign argument needed when replacing the actual return count by an upper bound is present. The saved re-evaluation leaves the P=27 and P=82 failing witnesses below their required 33-bit and 73-bit thresholds. Therefore the reported general exclusions remain **p <= 26 and p <= 81**. No stronger general cutoff follows from this shift in the supplied evidence.

### Three complete one-exception family exclusions

For `X^rY`, the identity `hW = J Delta + b^r R` is correct. Since `b` is a power of 2 and `Delta` is odd, integer closure implies `Delta | R`. The more precise denominator identity is also consistent. The text handles the degenerate residual `R=0` separately and does not use a size contradiction in that case.

For the three tabulated families, `R=JA(3^t-2^t)>0`. Hypothetical integer closure gives `delta < J A^(1-p)`. Positivity of the gap implies `t<p`, `Q<9p`; the table itself gives `D<3Q`. Combining the resulting upper bound with Laurent yields the necessary inequality that is contradicted for every real `p>=2048`.

The exact endpoint margin is `2388681/1250`, and the derivative upper bound is `2149/6400<3`. Both were independently recomputed with rational arithmetic during this review.

For the finite range `2<=p<=2047`, the ratio `Delta/R` decreases with `(3/2)^t`. Consequently checking the largest admissible positive `t` covers all smaller positive parameters. The saved independent audit reports 2045, 2045, and 2046 nonempty endpoints: **6136 endpoints in total**, covering 877300, 877300, and 1146724 parameter pairs. The sole size-test exception is the third family at `(p,t)=(2,1)`, with `Delta=5077565`, `R=13226976`, and nonzero remainder `3071846`. Its maximum admissible `t` is 1, so the exception leaves no lower positive parameter unchecked.

The uniqueness of the exceptional run prevents proper repetition. Exact positive rational realizations and the small-gap sequences are consistent with the closure algebra. The minimum-height formula diverges along the selected irrational-rotation subsequence; the manuscript correctly warns that this is not a proof that all integer lattice-height conditions hold.

### Smith form, prime powers, and rational fixed-modulus examples

The pure powers of 2 and 3 among the minors force the lower determinantal divisors to be 1; the final determinant is the closure difference in absolute value. The map from right-hand sides to `W mod Delta` is onto and annihilates the integer column image. Together with the matching index, this proves that the modular system is solvable exactly when `gcd(m,Delta) | W`, including moduli containing factors 2 or 3.

The example `Delta=1805=5*19^2`, `W=570` requires modulus 361 to detect failure; prime moduli alone do not suffice. The least detecting prime-power formula and the denominator invariance under repetition are consistent with the same obstruction.

The fixed-modulus construction explicitly distinguishes written length from primitive period. It establishes arbitrarily small positive gaps, unbounded rational minimum height, and avoidance of a preselected finite set of closure primes. It does not claim every constructed orbit is nonintegral, nor that an adaptively selected divisor of its actual closure difference is ineffective. Those scope limitations are necessary and are present.

### Other arithmetic and evidence boundaries

The sharp joint bridge envelopes combine a complete finite composition check with an analytic arbitrary-length tail. Their optimality is stated over abstract bridges satisfying the divisibility condition, rather than over bridges known to repeat in an integer cycle.

The four displayed candidate-height caps and counts, the threshold `39 kappa/40`, the inherited A3 partition totals, and the displayed A31 integer product were independently recomputed by small exact-arithmetic checks. These agree with the manuscript. The A3 extension uses containment in an existing completed domain; it is not a new run of that large enumeration. The conditional upstream A31 structural inputs remain explicitly outside the proved conclusions.

## Evidence consulted and limits of this review

Primary supporting materials included:

- The sharp Laurent proof note and saved record audit preserved in the [historical archive](../artifacts/A11_extension4_bundle_v2.zip), members `a11-cycle-study-20261205/extension4/sharp_laurent_proof.md` and `a11-cycle-study-20261205/extension4/sharp_laurent_records32_audit.json`.
- [Successor/descent-potential proof note](../research/extension5/descent_potential.md) and [height-shift review results](../research/extension5/review_height_shift_results.json).
- [One-exception proof note](../research/extension5/adaptive_proof_note.md) and [saved independent audit](../research/extension5/adaptive_audit_v2.json).
- [Bibliographic entries](../paper/references.bib), for consistency of the cited analytic input and the distinction between the immutable extension-four archive and the newer extension-five materials.

The review checked the mathematical reductions, exceptional cases, domain restrictions, stated numerical accounting, and consistency with saved audit outputs. It did **not** rerun the 6136-endpoint checker, the large 2^32 verification, the full A3 computation, or the external 2^71 verification; it did not compile TeX or Lean. Saved PASS records are supporting evidence, not a new independent execution by this reviewer. No manuscript source was edited by this reviewer. The review report itself is the only deliverable written.

The coordinating agent was notified of the actionable findings before this report was completed. Per the coordinating agent's final instruction, review stops at this version-specific report; later source changes remain subject to a separate diff check.
