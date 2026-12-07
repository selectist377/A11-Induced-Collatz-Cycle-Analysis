# Independent review of the bilingual multi-defect manuscript subsection

Publication copy: Markdown links are adjusted; command blocks are retained as historical instructions. Use the [README reproduction runner](README.md#reproduce-from-the-repository-root) for this publication checkout. The original bytes are preserved in the [sixth-extension archive](../../artifacts/A11_extension6_addendum.zip). Recorded original-note hashes refer to [the byte-identical original note](multi_defect_note_original.txt).

Review date: 2026-12-07. **Verdict: PASS; no mathematical, numerical, or translation blocker remains in the reviewed subsection.** The earlier Chinese logarithm wording typo has been corrected. Both versions now use the well-defined finite-ratio derivative `G_p'(x)`.

This review concerns the complete new subsection labelled `sec:multidefect`, including its theorem, proof, at-most-two-defect corollary, and closing scope paragraph. It does not certify edits elsewhere in the manuscript, the final typeset PDF, or a formal proof-kernel verification. The reviewer read but did not edit either publication source.

## Reviewed section fingerprints

The hash input is the exact UTF-8 byte slice beginning with the `\subsection{...}` containing `\label{sec:multidefect}` and ending immediately before the next `\subsection{...}` introducing the all-moduli closure discussion. Trailing blank lines in that slice are included. No whitespace, line-ending, or Unicode normalization is performed. These are section hashes, not whole-file hashes, so introduction and evidence-summary edits elsewhere do not invalidate this review.

| Language | Reviewed source and line interval at audit time | Bytes | SHA-256 of exact section extract |
|---|---|---:|---|
| English | [main_en.tex:757–844](../../paper/main_en.tex#L757-L844) | 6,116 | `a137489944293780317c1f8a33a19eb22bbed2e3223fca0ce793024bc167a7c4` |
| Chinese | [main_zh.tex:690–776](../../paper/main_zh.tex#L690-L776) | 5,276 | `606049107ee28060c8fe6d38cbb8331c32148cd416c4ffbeb3cf7ff4053a20cc` |

Both slices contain the same seven labels: `sec:multidefect`, `thm:multidefect`, `eq:spanclosure`, `eq:spanF`, `eq:spandelta`, `eq:spantail`, and `cor:twodefect`. Line numbers may move when preceding text changes; the extraction boundaries and hashes define the reviewed content.

## Mathematical and bilingual comparison

The following points were checked against the [complete independent derivation](multi_defect_independent_review.md), the [author working note](multi_defect_note_original.txt), and the independently executed exact certificate:

1. **Definitions and scope.** Both texts use one of the same three fixed templates throughout a word and introduce `n_i` for added ascent length, avoiding collision with the pre-existing bridge resource `t_i`. A span contains every positive `n_i` and may contain internal zero entries. The equivalence between `s<=floor(3p/4)` and a consecutive base run of length at least `ceil(p/4)` is correct. The claimed absence of a global bound on defect count or magnitude is as `p` varies; individual positive-gap words still obey `T<p`.

2. **Affine identity and cancelled condition.** Substitution into `v_i=(b-A)y_i-J` yields the stated residual `JA(3^{n_i}-2^{n_i})`. Composition after the leading zero run gives `Delta v_0=b^{p-s}JA F` with the correct prefix/suffix powers. Since `gcd(Delta,6)=1`, cancelling the two- and three-parts gives `j=(7,1,7)` and the necessary condition `Delta | jF`. Both manuscripts preserve the exact denominator identity `d/gcd(d,h)=Delta/gcd(Delta,jF)` and do not mistake this necessary residual condition for unconditional sufficiency of integer closure.

3. **Positive telescoping bound and strictness.** The displayed sum equals `F/3^T`; replacing `b^i A^{s-1-i}` by `b^{s-1}` is justified by `A<b`. The remaining factors telescope to `1-(2/3)^T`, including zero entries. For `T>0`, `F>0` and the final factor is strictly below one. Thus the sequence `delta<exp(delta)-1<=...<j A^{-p}b^{s-1}` has the correct weak and strict inequalities. The proof does not assume a positive real boundary is integral.

4. **Laurent hypotheses and entire analytic tail.** Both versions use `T<p`, `Q<9p`, and `D<3Q`, inherited from these templates. The elementary strict logarithm estimates give slopes exceeding `5/8,5/8,221/120`; `j/b<1` makes `log(delta)<-5p/8`. Combining with the frozen Laurent specialization yields the necessary inequality `5p/8<28 max(log(36p)+19/50,10)^2` in the correct direction. At `p0=8192`, the stated rational margin `20068/625` is positive and the derivative bound `2359/25600` is below `5/8`. The logarithmic derivative decreases thereafter; the constant branch has derivative zero. This covers the entire real tail, not samples. The review uses the previously checked Laurent specialization; it does not re-prove the external theorem.

5. **Finite reduction.** The proof certifies the greatest admissible nonnegative `T` by exact powers at that integer and its successor. Empty positive ranges are skipped. The derivative of `G_p(x)=(b^p-A^p x)/(j b^{s_0-1}(x-1))` is `(A^p-b^p)/(j b^{s_0-1}(x-1)^2)<0`. Hence the largest `T` and largest span bound are the worst case. The finite interval `2<=p<=8191` meets the tail `p>=8192` with no gap.

6. **Boundary cases and corollary.** Both proofs explicitly dispose of `T=0` using the nonintegral fixed points `J/(b-A)`. The corollary correctly adds `p=1` via `T<p`. With two positive defects, `T>=2` forces `p>=3`; the largest zero gap is at least `ceil((p-2)/2)>=ceil(p/4)`. There is no surviving `p=4` alternating exception: `(1,0,1,0)` has span `3` and is directly covered. Primitivity or reduction to a shorter period is not required.

7. **Meaning of the closing restriction.** Both languages leave dispersed words without the required base run, other base lengths, and mixed bridges unresolved, and explicitly avoid a complete exclusion of all `a_*=0,1,2` cycles. The Chinese and English theorem/corollary qualifiers match. No return-count cutoff from a separate full-word enumeration is raised by this theorem.

## Numerical evidence and exact agreement

The current independent checker was implemented without importing or executing the author's checker. The full ordered streams of records `(p,T_max,s_0,Delta,upper bound)` match by their SHA-256 digests, not only by aggregate counts.

| Template `a` | Nonempty endpoint checks | Positive `(p,T)` pairs covered by monotonicity | Minimum exact ratio | Location `(p,T,s_0)` |
|---:|---:|---:|---|---|
| 0 | 8,189 | 14,054,252 | `6487/224` | `(3,1,2)` |
| 1 | 8,189 | 14,054,252 | `6487/32` | `(3,1,2)` |
| 2 | 8,190 | 18,366,606 | `267443361963083/469762048` | `(4,2,3)` |
| Total | 24,568 | 46,475,110 | All strictly greater than one | No exceptions |

Every number and minimum location in the two manuscript subsections agrees with this table. The 46,475,110 figure counts parameter pairs, not defect words; both manuscripts correctly say so. Coverage of all permitted placements comes from the analytic bound and monotonicity.

The evidence artifacts were verified to retain their recorded source hashes at the time the section fingerprints above were computed:

| Evidence artifact | SHA-256 |
|---|---|
| [Independent checker](multi_defect_independent_check.py) | `6257e9e144f0b500b37411982fd2860c68d2e4fcd14c81c7f7e49b418fd6c278` |
| [Current independent audit JSON](multi_defect_independent_audit.json) | `092a86708c63529d4f738a739a29de116acc55d4f54ba6deefc4c2824f299162` |
| [Author checker](multi_defect_check.py) | `ec28991fec13c0fa0c5b502af89b284b180fc8f13387aa1e73c0f01bb2364082` |
| [Author JSON](multi_defect_check.json) | `96b5046610e0ceb96488488f5af3ca590cc8076f3e67083a5b1b10153953f95a` |
| [Author original working note](multi_defect_note_original.txt) | `00b4805efc04fdeeab44bc7af0e7ab19e69b4b830c3bfe74bb6efa96f985eb04` |

The original note's corrected supplementary replay total is **16 rational words / 1,365 ordinary steps**. It was independently reproduced and does not affect the endpoint theorem totals. The retired `1,481` replay-step figure should not be used elsewhere. The reviewed subsection itself does not contain a replay-step total.

## Reproducing the section fingerprints

From the publication repository root, this read-only command reproduces the section hashes without depending on their current line numbers:

```sh
python - <<'PY'
from pathlib import Path
from hashlib import sha256
for language in ('en', 'zh'):
    path = Path('paper') / f'main_{language}.tex'
    data = path.read_bytes()
    marker = b'\\label{sec:multidefect}'
    if data.count(marker) != 1:
        raise ValueError('ambiguous section label')
    label = data.index(marker)
    start = data.rfind(b'\\subsection{', 0, label)
    end = data.index(b'\\subsection{', label + len(marker))
    section = data[start:end]
    print(language, len(section), sha256(section).hexdigest())
PY
```

Changes outside the slices do not require this scope review to be repeated. A change to either reviewed slice requires checking that change and recording its new digest. Publication staging, adapted links, manuscript compilation, and review of surrounding introduction/evidence text remain the parent agent's work; the two reviewed sections are ready for that integration.
