# Sixth extension: concentrated ascent defects and normalized-gap bounds

This directory supplies the sixth-extension proofs, finite certificates, and scoped reviews for the [publication overview](../../README.md). It extends the [fifth-extension one-defect proof](../extension5/adaptive_proof_note.md); the [fifth-extension guide](../extension5/README.md) describes that earlier result. The complete-return definitions and analytic inputs are in the [English manuscript](../../paper/main_en.tex) and [Chinese manuscript](../../paper/main_zh.tex).

**These are partial exclusions of nontrivial positive integer Collatz cycles, not a proof of the Collatz conjecture or an exclusion of all integer cycles.** The infinite parts are mathematical proofs using stated analytic inputs; the finite programs are not formal proof-kernel verification. No historical full-height computation is rerun by the reproduction command below.

## Concentrated-defect theorem

Choose one fixed row for the entire cyclic word. At return `i`, increase the base ascent `ell` by a nonnegative integer `t_i`; keep its bridge unchanged. Write `p` for the complete-return count and `T=sum(t_i)`.

| Boundary valuation `a` | Base ascent `ell` | Fixed bridge | Base equation | Cancelled multiplier `j` |
|---:|---:|---|---|---:|
| 0 | 1 | `(2,2)` | `32y' = 27y + 7` | 7 |
| 1 | 2 | `(3)` | `32y' = 27y + 6` | 1 |
| 2 | 6 | `(2,5)` | `8192y' = 6561y + 2016` | 7 |

With the base equation written `by'=Ay+J`, the perturbed equations are `b 2^{t_i} y_{i+1}=A 3^{t_i} y_i+J 2^{t_i}`. For positive gap `Delta=b^p 2^T-A^p 3^T>0`, **integer closure is impossible whenever the cyclic word has at least `ceil(p/4)` consecutive base blocks** (`t_i=0`). Equivalently, every positive defect fits inside a cyclic span of at most `floor(3p/4)` consecutive blocks. A span counts positions, including internal zeros; it is not the number of positive defects.

The all-base case `T=0` is excluded separately by its nonintegral fixed points. The theorem consequently excludes **every arrangement with at most two positive defects**, with no bound on the return count, no fixed upper bound on defect magnitudes, and no positive lower bound on the logarithmic gap. Arbitrarily many positive defects are allowed when they satisfy the span condition.

The [full proof](multi_defect_note.md) derives the necessary condition `Delta | jF` and the uniform bound `0<F<=b^{s-1}(3^T-2^T)`. It also retains the exact denominator identity `d/gcd(d,h)=Delta/gcd(Delta,jF)`, where `h=b-A` and `d` is the reduced closure denominator: residual divisibility alone is not asserted to be sufficient for integer closure. Laurent's previously reviewed logarithmic estimate excludes the entire tail `p>=8192`; exact endpoint inequalities settle the finite front. See the [independent mathematical review](multi_defect_independent_review.md) and [bilingual subsection review](multi_defect_manuscript_review.md) for their precise dependencies and review boundaries.

The theorem leaves unrestricted defect placements, other base ascents, and mixed bridges unresolved. The fixed primitive rational witness `p=284,T=119` has longest zero run `2`, below the required `71`; its residual exceeds `Delta` at every useful defect-start cut, yet it is nonintegral. It demonstrates a limit of this size argument, not an integer counterexample.

## Separate normalized-gap and height result

The [rho proof note](rho_scaling_note.md) treats the three low-valuation layers using `rho=(D log 2-Q log 3)/(D-Q)>0`, where `Q` counts ordinary odd steps and `D` is their total binary exponent. For `a in {0,1,2}`, assume minimum boundary valuation `a*>=a` and minimum shifted boundary `Z>=N>=4`. In this paragraph use `(beta,tau)=(1/2,1),(3/4,2),(63/64,5)` respectively, independently of the integer block constants above. Then

```text
rho <= R(N) = -log(1-beta/N)/tau
     < U(N) = beta(2N-beta)/(2 tau N(N-beta))
     < V(N) = beta/(tau(N-beta)).
```

Thus `rho>=U(N)`, including equality at that rational threshold, excludes every return count under these hypotheses. The separate note proves an additional equality classification giving `rho<R(N)` for these integer layers; the [scoped rho manuscript review](rho_manuscript_review.md) explains that the publication paragraphs retain the conservative chain and do not adopt that stronger logarithmic-endpoint claim.

The asymptotic `H(rho)~beta/(tau rho)` describes a height envelope, not the actual minimum heights of integer cycles. At a fixed verified height, this filter does not cover arbitrarily small positive gaps. The evaluated `N=2^32` column uses earlier completed local descent computations; `N=2^71` additionally relies on Bařina's published external verification. Neither full-height computation is repeated here. The general return-count bounds `p<=26` and the externally conditional `p<=81` are not increased by these results.

## What the finite evidence counts

The [author certificate](multi_defect_check.json) and [current independent audit](multi_defect_independent_audit.json) agree on the complete ordered finite endpoint streams, not merely their totals.

| Quantity | Count | Exact meaning |
|---|---:|---|
| Nonempty finite endpoints | 24,568 | One worst positive-`T` endpoint per applicable `p<8192` and template; every inequality is strict, with no exceptions. |
| Positive `(p,T)` parameter pairs | 46,475,110 | Covered by endpoint monotonicity, summed over the three templates; **not a count of defect words or compositions**. |
| Small defect words | 7,425 | All nonnegative defect vectors with `p<=10` and positive gap, including all-base words, summed over the three templates. |
| Rotations | 69,693 | Author checks of those small words at every rotation. |
| Compressed span identities | 21,485 | Author checks of all available compressed spans in that small domain. |
| Supplementary rational replays | 16 words / 1,365 ordinary steps | Exact state-by-state replays, including the 971-step dispersed witness. |

The 24,568 endpoints and 46,475,110 pairs do not enumerate all defect words: the uniform span bound and monotonicity establish that coverage analytically. The small-domain word checks test the identities; they do not by themselves prove the unbounded theorem. The independent small-word implementation uses a selected longest-zero-run rotation, so it does not claim to duplicate all 69,693 author rotation checks. The author's 447,077 ordinary steps reconstructed algebraically across the small domain are separate from the 1,365 state-by-state replay steps.

The [author checker](multi_defect_check.py) and [independent checker](multi_defect_independent_check.py) are separately implemented. The independent checker neither imports nor executes the author checker. It compares exact endpoint serializations and source/input hashes after performing its own arithmetic. Its final source SHA-256 is `6257e9e144f0b500b37411982fd2860c68d2e4fcd14c81c7f7e49b418fd6c278`; the current audit file SHA-256 is `092a86708c63529d4f738a739a29de116acc55d4f54ba6deefc4c2824f299162`.

The [initial independent results](multi_defect_independent_results.json) and [first independent comparison](multi_defect_independent_comparison.json) are **historical records**, produced before later checker additions. They are not certificates for the current checker source and are not substituted for the final audit during reproduction.

## Original files, archive, and publication adaptations

The [sixth-extension original archive](../../artifacts/A11_extension6_addendum.zip) preserves the original study files under `a11-cycle-study-20261205/extension6/`, including its embedded manifest. The [package record](../../artifacts/EXTENSION6_PACKAGE_RECORD.json) records archive, original-member, and publication-copy hashes. The archive and original study files retain their original bytes; publication adaptations have separately recorded hashes.

* Multi-defect Python and JSON publication files retain their original bytes. The publication Markdown copies adapt source links; their bytes need not match the historical note hashes. The [original author note](multi_defect_note_original.txt) is the byte-identical text bound by the final independent audit, with SHA-256 `00b4805efc04fdeeab44bc7af0e7ab19e69b4b830c3bfe74bb6efa96f985eb04`. Historical author-note bindings refer to this text, not to the adapted Markdown proof.
* The original rho note, checker, and JSON are preserved inside the original archive. Their historical source bindings describe the publication inputs at the time of that original audit; they are not certificates for subsequent manuscript edits.
* The publication [rho note](rho_scaling_note.md), [rho checker](rho_scaling_check.py), and [rho certificate](rho_scaling_check.json) are explicitly adapted versions. The checker binds the adapted note; its JSON also records the current checker hash. Earlier manuscript and root README hashes remain historical provenance metadata, not live requirements on those mutable files. The documented adaptation preserves the mathematical functions and mathematical result fields. The separate manuscript review binds only its named excerpts, not every current publication file.

Legacy workspace-root command blocks in the historical multi-defect narratives describe the original directory layout. For this publication checkout, use the runner below: it reconstructs that layout in a fresh destination and supplies the byte-identical original note. Directly moving the unmodified independent checker to another layout does not update its frozen-input lookup.

## Reproduce from the repository root

Use Python **3.9 or newer**, with only the standard library. Python 3.9 is the syntax/compatibility baseline, not a claim that a full execution was performed under every supported interpreter. The saved final independent audit records an actual **Python 3.14.6** run; a syntax check for 3.9 does not constitute a 3.9 runtime test. The [completed publication reproduction report](../../verification/publication_extension6.json) also records Python 3.14.6 and **PASS** for all four commands: author, independent, rho normal, and rho optimized. A fresh reproduction report records the interpreter actually used, elapsed times, and results.

From the repository root, run this exact command with a destination directory and report filename that do not yet exist:

```sh
python3 -B tools/reproduce_extension6.py --destination .work/extension6-reproduction --report .work/extension6-reproduction.json
```

The [reproduction runner](../../tools/reproduce_extension6.py) also defaults its destination to `.work/extension6-reproduction` under the repository root. An alternative invocation, again requiring that destination and its report filename to be fresh, is:

```sh
python3 -B tools/reproduce_extension6.py --report .work/extension6-check.json
```

Choose one invocation; these are alternatives, not sequential commands. The destination must not exist, and `--report` is required and must name a nonexistent file. For another attempt, including after a failed run, choose new values for both options. Existing output paths are refused.

The runner makes byte-identical copies of the two multi-defect checkers, the original author note, and the frozen fifth-extension proof in the required directory layout. It runs both checkers, verifies source/input bindings, compares every stable JSON result and the complete endpoint-stream digests, and records fresh certificates and logs. Only documented execution-dependent fields and relocated paths are normalized after their bindings are verified. It also runs the publication rho checker with `--check` in both normal and optimized (`-O`) modes; those checks regenerate in memory and require exact agreement with the saved rho JSON bytes.

Run the overall command without `-O`: the author checker requires enabled assertions. The runner verifies that its publication inputs remain unchanged. Its report certifies the stated computations and comparisons; it does not formalize Laurent's theorem or the infinite-tail proofs, rerun the historical `2^32` or external `2^71` height computations, or prove unrestricted integer closure.
