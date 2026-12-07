# Final targeted mathematical review

Date: 7 December 2026 (Asia/Shanghai).

## Scope and final versions

This is the requested short follow-up to the [earlier manuscript review](manuscript_review.md), not a fresh whole-manuscript review. Scope: the four previously reported English changes; the extension-five evidence paragraphs; selected core English/Chinese theorem statements and their coverage restrictions; and the README low-valuation normalized-gap table and its derivation from the joint-height corollary.

**Conclusion: no unresolved finding remains within this limited scope.** The four prior repairs are complete. Two additional low-severity issues found during this pass were corrected by the coordinating agent and the corrections were read back. The specified substantive conclusions and the three README thresholds are consistent.

The final source hashes were independently checked after those corrections:

| Reviewed file | Lines | SHA-256 |
|---|---:|---|
| [English manuscript](../paper/main_en.tex) | 930 | `1db5a693c498377c1eed8e94088bcf6ac74be85b0baefede8131a74e5d852e7b` |
| [Chinese manuscript](../paper/main_zh.tex) | 815 | `6f19ce20798d85a18c6cba59d8b62c9dc8eea0f886494589dc3ff98e602437eb` |
| [Project README](../README.md) | 109 | `d2421df8a85fa4b142223482fe22ee543acb41505acce7e7d1d1797b04f560df` |

The [paper reproduction README](../paper/README.md), hash `ab0445cf23ca092240737412c69f9242bf3242a4af75b6d006899e1395ad9852`, was also read for the extension-five version and reproduction claims. The requested initial English freeze was `9cd8086806be00fa05aa2c040d435db45f3e4c32a9c2660a25fc72585f7b1794`; its only subsequent mathematical change in this pass is the explicit domain condition described below. The final Chinese title has an explicit LaTeX line break; typography was not assessed by this review.

## Local findings corrected during this pass

1. **P=81 cutoff: corrected.** [Chinese line 388](../paper/main_zh.tex#L388) now gives `q_0=9444732965739290427392=2^73`, matching the P=81 external-certificate entry of the saved independent audit in the [historical archive](../artifacts/A11_extension4_bundle_v2.zip), member `a11-cycle-study-20261205/extension4/sharp_laurent_records32_audit.json`, lines 137–146. Previously it incorrectly gave `18889465931478580854784=2^74`, the P=82 cutoff. The P=81 record has 98 intervals and 93+5 successful witnesses. This was a certificate-description error, not a failure of the P=81 exclusion.

2. **Domain of the new gap filter: corrected.** [English line 509](../paper/main_en.tex#L509), [Chinese line 448](../paper/main_zh.tex#L448), and [README line 31](../README.md#L31) now require `Z >= N >= 4`. This ensures `N>b_a`, making both `-log(1-b_a/N)` and the positive-denominator comparison valid. The previously advertised N=2^32 and N=2^71 columns were already within that domain.

## Four prior repairs: verified

| Item | English location | Result |
|---|---|---|
| Define the ternary-free odd part before use | [Line 285](../paper/main_en.tex#L285) | `h_i=q_i/3^{a_i}` and the integer factorization are explicit. |
| Allow zero exceptional edges | [Line 347](../paper/main_en.tex#L347) | The last comparison is non-strict, with strictness restricted to `n_S>0`. |
| Derive the Laurent domain directly for the three families | [Line 670](../paper/main_en.tex#L670) | `d_0<3q` gives `D=d_0p+t<3(qp+t)=3Q` without invoking an integer-cycle gap lemma. |
| Quantify modular solvability | [Line 715](../paper/main_en.tex#L715) | The left side explicitly asserts existence of a solution vector modulo m. |

The corresponding Chinese definitions and displays at lines 243, 305, 603, and 648 agree.

## Extension-five evidence paragraphs

The [English evidence paragraphs](../paper/main_en.tex#L868) identify the current v2 certificate and audit, retain unversioned outputs as provenance, and separate the new results from the immutable extension-four bundle. This matches the delivered evidence.

Reading the [v2 independent audit](../research/extension5/adaptive_audit_v2.json) and summing its saved fields confirms:

- `2045+2045+2046=6136` endpoints and `877300+877300+1146724=2901324` covered parameter pairs.
- The unique magnitude-test exception `(p,t)=(2,1)`, with `Delta=5077565`, `R=13226976`, and nonzero remainder `3071846`.
- Eighteen rational replay words totaling 33,887 ordinary odd steps, and five listed rejected corruption classes.

The [saved successor check](../research/extension5/descent_checks_results.json) records 250,000 starts, 249,484 defined returns, and 516 undefined returns that reach one. Its two specified-family lists contain 32 checks each, giving the stated 64.

Fresh SHA-256 checks of the two one-exception programs, their v2 certificate and audit, and the successor program and saved result agree with the source digests in the [package record](../artifacts/EXTENSION5_PACKAGE_RECORD.json). The [addendum archive](../artifacts/A11_extension5_addendum.zip) matches its recorded hash `f178a38fa8dc1f4f0d643b3236378808b7955e22789dcca88af2fe45c734a92d`. The reproduction instructions specify fresh outputs and the v2 input. The text correctly assigns infinite-parameter coverage to the proofs rather than to the finite replay examples.

These checks validate the paragraph's file identification, counts, and stated evidence boundaries. They are not new executions of the endpoint or successor programs or an audit of every package member.

## English/Chinese comparison within scope

The inspected statements and adjoining restrictions agree on:

- The general all-valuation, all-positive-gap exclusions `p<=26` with local height verification and `p<=81` with the published external height verification. Neither version equates p with the ordinary local-minimum count.
- The sharp integer return bound, its equality family, and the joint bridge constants. The A3 consequence uses the inherited completed domain and threshold `39 kappa/40`.
- Integer successor compensation, its aggregate memory inequality, and shift `391/125` for `N>=1024`. Both versions retain the 26/81 cutoffs and explicitly say that the corrected height need not decrease at each step.
- The three one-exception families `(ell,w)=(1,(2,2)), (2,(3)), (6,(2,5))`, with `p>=2`, `t>=1`, positive closure gap, and exactly one longer ascent. Both exclude integer closure for every such parameter pair, retain exact primitive rational realizations, and describe subsequences with gap tending to zero and minimum rational height tending to infinity. Neither extends this result to multiple exceptional blocks or arbitrary bridge mixtures.
- The fixed-modulus rational theorem, including exact valuations and the specified large-height conditions, without claiming that every constructed member is nonintegral.

No scope-changing translation discrepancy was found in those statements. The numerical cutoff discrepancy above is now repaired. This is not a line-by-line certification of the complete Chinese translation.

## README low-valuation thresholds

For `a_*>=a`, the joint-height corollary gives

```text
Z <= b_a/(1-exp(-t_a*rho)).
```

For `Z>=N>=4`, rearrangement and `-log(1-x)<x/(1-x)` for `0<x<1` give

```text
rho <= -log(1-b_a/N)/t_a < b_a/[t_a(N-b_a)].
```

The [joint-bridge table](../paper/main_en.tex#L475) has `(b_a,t_a)=(1/2,1),(3/4,2),(63/64,5)` for a=0,1,2. Substitution gives exactly:

| a | Necessary strict rational upper bound | Therefore excluded |
|---:|---|---|
| 0 | `rho < 1/(2N-1)` | `rho >= 1/(2N-1)` |
| 1 | `rho < 3/(8N-6)` | `rho >= 3/(8N-6)` |
| 2 | `rho < 63/(320N-315)` | `rho >= 63/(320N-315)` |

Equality with the displayed rational threshold is excluded too. These are exact sufficient exclusion thresholds, not claims of optimality for the rational relaxation. The return count does not enter the resource-weighted cycle bound, so no upper bound on p is needed. Each row applies to every `a_*>=a`, as stated.

The six decimal approximations agree with direct evaluation of the exact rationals. The local column uses the completed local descent computations; the other additionally assumes Bařina's published height verification. A nontrivial cycle cannot contain an ordinary integer below the verified height, so its shifted minimum Z is at least that height; the conservative substitutions N=2^32 and N=2^71 are valid. The README expressly preserves the unresolved general small-positive-rho region.

## Execution boundaries

Only this report was written by this reviewer. The follow-up used targeted reads, saved-record comparisons, hashes, and small exact-arithmetic/decimal calculations. It did not compile either language, rerun the 6136-endpoint checker, rerun the million-scale successor checks, repeat historical large computations, or perform Lean verification. It does not certify unrelated edits since the earlier whole-manuscript review. The conclusions are bound to the final hashes above and to the limited scope stated here.
