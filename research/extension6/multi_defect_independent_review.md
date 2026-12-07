# Independent review of the fixed-bridge multi-defect exclusion

Publication copy: Markdown links are adjusted; command blocks are retained as historical instructions. Use the [README reproduction runner](README.md#reproduce-from-the-repository-root) for this publication checkout. The original bytes are preserved in the [sixth-extension archive](../../artifacts/A11_extension6_addendum.zip). Recorded original-note hashes refer to [the byte-identical original note](multi_defect_note_original.txt).

Review date: 2026-12-07. This review uses the strengthened target communicated during the review: a cyclic zero run of length at least `ceil(p/4)`, equivalently defect span at most `floor(3p/4)`, and the cancelled multipliers `j=(7,1,7)`. The earlier `ceil(p/3)` target is a consequence, but its uncancelled exceptional endpoint is no longer needed.

**Mathematical verdict: PASS for this restricted theorem, with Laurent's estimate taken from the frozen, previously reviewed proof.** The independent finite calculation passes every one of 24,568 nonempty endpoints. There is no exceptional endpoint after cancellation. The proof excludes every arrangement with at most two positive defects within the three specified templates. It does not exclude arbitrary arrangements with more defects or arbitrary fixed-bridge words.

The frozen inputs read were [the extension-five proof](../extension5/adaptive_proof_note.md) and [the English paper](../../paper/main_en.tex), specifically its Laurent substitution and one-exception proof. Neither was modified by this reviewer. The independent implementation is [multi_defect_independent_check.py](multi_defect_independent_check.py); its **current, source-matched certificate** is [multi_defect_independent_audit.json](multi_defect_independent_audit.json). The [initial standalone run](multi_defect_independent_results.json) and [first exact-stream comparison](multi_defect_independent_comparison.json) predate later additions to the checker and are historical provenance records, not certificates for its current source.

## 1. Exact statement and all boundary cases

Choose one row, and use that row for every block:

| Boundary label `a` | Base ascent `ell` | Bridge | `q` | `d0` | `A` | `b` | `J` | `j` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 | `(2,2)` | 3 | 5 | 27 | 32 | 7 | 7 |
| 1 | 2 | `(3)` | 3 | 5 | 27 | 32 | 6 | 1 |
| 2 | 6 | `(2,5)` | 8 | 13 | 6561 | 8192 | 2016 | 7 |

Here `j` is `J` after removing its factors of 2 and 3. For `p>=2` and integers `t_i>=0`, the block equations in `y=(u+1)/4` are

\[
 b2^{t_i}y_{i+1}=A3^{t_i}y_i+J2^{t_i},\qquad
 T=\sum_i t_i,\qquad
 \Delta=b^p2^T-A^p3^T.
\]

The theorem concerns words with a cyclic zero run of length at least `ceil(p/4)`. For `T>0`, take a longest zero run, rotate it to the beginning, and write its length as `r`. The remaining interval has length `s=p-r`, starts and ends with positive defects, and can contain internal zeros. Thus `s<=floor(3p/4)`. Span is **not** the number of positive defects; a sparse but widely separated support can have a large span.

If `Delta<0`, the ordinary positive affine closure numerator gives no positive fixed point. Equality `Delta=0` is impossible, since it equates a positive power of 2 with a positive power of 3. It is therefore enough to handle `Delta>0`.

If `T=0`, every block is the same contraction. Its unique periodic point is its fixed point `y=J/(b-A)`. The reduced values are `7/5`, `6/5`, and `288/233`, all nonintegral. This case must not be inferred from a positive-residual estimate. For completeness, `p=1` also has only `T=0` under `Delta>0`, because all three templates satisfy `A<b<3A/2`.

## 2. Independent residual derivation and unit cancellation

Put `h=b-A>0` and `v_i=h y_i-J`. Multiplying the block equation by `h` and then subtracting `J b2^{t_i}` gives exactly

\[
 b2^{t_i}v_{i+1}
 =A3^{t_i}v_i+JA(3^{t_i}-2^{t_i}).
\]

The zero blocks have no residual. Index the remaining span by `i=0,...,s-1`, and put

\[
 P_i=\sum_{j<i}t_j,\qquad S_i=\sum_{j>i}t_j,
\]
\[
 F=\sum_{i=0}^{s-1}(3^{t_i}-2^{t_i})\,
       b^i A^{s-1-i}2^{P_i}3^{S_i}.
\]

Composition in the shifted coordinate gives

\[
 \boxed{\Delta v_0=b^r JA F.}
\]

This identity was independently checked by reconstructing the entire ordinary `3n+1` composition, as well as by a separate recurrence for `F`; the author program was not imported. In the original `y` coordinate, if `Delta y_0=W`, the same identity reads

\[
 hW=J\Delta+b^r JA F.
\]

The number `Delta` is odd and not divisible by 3. Thus `b`, `A`, and the removed 2- and 3-parts of `J` are units modulo `Delta`. Integer closure therefore implies

\[
 \boxed{\Delta\mid jF.}
\]

This is a **necessary** condition, not an unqualified sufficiency assertion: multiplication by `h` need not be invertible modulo `Delta`. More precisely, if `d=Delta/gcd(Delta,W)` is the reduced denominator, then

\[
 \frac d{\gcd(d,h)}=\frac\Delta{\gcd(\Delta,jF)}.
\]

The cancellation is legitimate for every allowed `T`, independently of whether an integer cycle exists. In particular, the earlier one-defect residual `JA(3^T-2^T)` can also be cancelled in this way; the new computation need not retain its old small exceptional magnitude comparison.

## 3. Uniform span bound and finite endpoint reduction

Each summand of `F` is nonnegative, and at least one is positive for `T>0`. Because `A<b`,

\[
 0<F\le b^{s-1}\sum_{i=0}^{s-1}
 (3^{t_i}-2^{t_i})2^{P_i}3^{S_i}
 =b^{s-1}(3^T-2^T).
\]

The equality is the elementary telescoping product identity: successively replace each factor `3^{t_i}` by `2^{t_i}` in the product `3^T`, and add the differences. It remains valid when internal defects vanish.

Consequently integer closure requires

\[
 \Delta\le jF\le B(p,T,s),\qquad
 B(p,T,s):=j b^{s-1}(3^T-2^T).
\]

For fixed `p,s` and `x=(3/2)^T>1`,

\[
 \frac{\Delta}{B}
 =\frac{b^p-A^p x}{j b^{s-1}(x-1)},\qquad
 \frac{d}{dx}\frac{\Delta}{B}
 =\frac{A^p-b^p}{j b^{s-1}(x-1)^2}<0.
\]

The bound also increases with `s`. It therefore suffices to check the largest admissible integer `T` and `s=floor(3p/4)` for every `p`. The endpoint is certified exactly by

\[
 b^p2^{T_{\max}}>A^p3^{T_{\max}},\qquad
 b^p2^{T_{\max}+1}<A^p3^{T_{\max}+1}.
\]

The independent checker maintains `U=b^p2^T` and `V=A^p3^T` by integer multiplication. Increasing `p` multiplies them by `b,A`; while `2U>3V`, increasing `T` multiplies them by `2,3`. It then checks both endpoint signs. No logarithm, author endpoint proposal, or author code is used. Sparse direct-power reconstruction separately audits the cursor invariants. For `2<=p<=8191` the result is:

| `a` | Nonempty endpoints | Positive `(p,T)` pairs covered | Minimum exact `Delta/B` | Location `(p,T,s)` |
|---:|---:|---:|---|---|
| 0 | 8,189 | 14,054,252 | `6487/224` | `(3,1,2)` |
| 1 | 8,189 | 14,054,252 | `6487/32` | `(3,1,2)` |
| 2 | 8,190 | 18,366,606 | `267443361963083/469762048` | `(4,2,3)` |
| Total | 24,568 | 46,475,110 | Every ratio exceeds 1 | No exceptions |

The first two rows have `T_max=0` at `p=2`, so that value contributes no nonempty endpoint. The total pair count counts `(p,T)` parameter pairs, not distinct defect compositions or words. Monotonicity and the uniform span bound provide the word coverage analytically.

## 4. Infinite tail, with every inequality derived

Let

\[
 \delta=(d_0p+T)\log2-(qp+T)\log3>0.
\]

From necessary divisibility and the span bound,

\[
 e^\delta-1
 =\frac\Delta{A^p3^T}
 \le jA^{-p}b^{s-1}\bigl(1-(2/3)^T\bigr)
 <jA^{-p}b^{s-1}.
\]

Since `0<delta<e^delta-1`,

\[
 \log\delta<\log(j/b)-p\log A+s\log b.
\]

Using `s<=3p/4` and `j/b<1`,

\[
 \log\delta<-p\bigl(\log A-\tfrac34\log b\bigr).
\]

For an elementary strict lower bound,

\[
 \log3=2\sum_{k\ge0}\frac{(1/2)^{2k+1}}{2k+1}>\frac{13}{12}.
\]

Also `exp(7/10)>12013/6000>2`, using only terms of degrees 0 through 3 of its positive Taylor series; hence `log2<7/10`. Therefore

\[
 q\log3-\tfrac34d_0\log2>
 q\frac{13}{12}-\tfrac34d_0\frac7{10}
 \in\left\{\frac58,\frac58,\frac{221}{120}\right\}.
\]

All three templates consequently give

\[
 \boxed{\log\delta<-\frac58p.}
\]

The inequalities `A<b<3A/2` imply `T<p` whenever `Delta>0`, so

\[
 Q=qp+T<9p,\qquad D=d_0p+T<3Q.
\]

The Laurent specialization in the frozen paper therefore applies without a verified-height input, a coprimality hypothesis on `D,Q`, or a positive gap cutoff:

\[
 \log\delta>-28\max\{\log(4Q)+19/50,10\}^2
 \ge-28\max\{\log(36p)+19/50,10\}^2.
\]

The second comparison is in the correct direction: replacing `Q` by a larger quantity weakens the lower bound. This review checks that specialization's hypotheses and its use here; it does not independently re-prove Laurent's external theorem or redo the previous original-source literature audit.

At `p0=8192=2^13`, `log36<4`. For example `exp(4)>643/15>36` by its degree-five positive Taylor partial sum. Thus

\[
 \max\{\log(36p_0)+19/50,10\}<
 4+13\cdot\frac7{10}+\frac{19}{50}=\frac{337}{25}=:H_0.
\]

Exact rational arithmetic gives

\[
 \frac58p_0-28H_0^2=\frac{20068}{625}>0,\qquad
 \frac{56H_0}{p_0}=\frac{2359}{25600}<\frac58.
\]

For the logarithmic branch, the derivative of the right side is
`56(log(36p)+19/50)/p`. Its inner quotient decreases for `p>=p0`, since its derivative has numerator `1-log(36p)-19/50<0`. The constant branch has derivative zero. The right side thus grows strictly more slowly than `5p/8` after an already strict endpoint separation. This excludes **every real `p>=8192`**, not merely sampled integer values. The finite segment and analytic tail meet with no gap.

## 5. At most two positive defects and the former alternating exception

The corollary concerns the count of positive `t_i`, not their sum `T`.

With no positive defects, the nonintegral fixed-point argument applies. With one positive defect, the zero run has length `p-1`, which meets the required threshold. With exactly two positive defects and `p>=3`, the two cyclic zero gaps have total length `p-2`, hence the longer has length at least

\[
 \left\lceil\frac{p-2}{2}\right\rceil\ge
 \left\lceil\frac p4\right\rceil.
\]

For `p>=4` this follows already from `(p-2)/2>=p/4`; at `p=3` both ceilings equal 1. At `p=2`, two positive defects force `T>=2`, contradicting `T<p`. Thus the corollary covers every arrangement and every allowed positive magnitude with at most two positive defects in each specified template.

The former narrow-span gap `a=2,p=4,(t_i)=(1,0,1,0)` is **directly covered** now: its longest zero run is 1 and its span is 3, exactly `floor(3p/4)`. No reduction to a shorter cycle is needed. As a separate consistency check, the word repeats a two-block one-defect word. Reconstructing both ordinary compositions gives the same reduced denominator `5077565`; the two-block gap is also `5077565`. Repetition cannot create integer closure from this nonintegral shorter word. This secondary check does not need to be a missing branch of the new proof.

## 6. Scope, computational independence, and completed comparison

The proof permits arbitrarily many positive defects **inside a sufficiently short cyclic span**. It does not assert that every word has such a span, that a small number of defects automatically controls every larger defect count, that every resulting rational word is primitive, or that every low-valuation cycle uses one of these fixed templates. Mixed bridges, other baseline ascents, and unrestricted spread arrangements remain outside the theorem. No existing full-word return-count cutoff is increased by this theorem.

The independent checker reconstructs each template and the longer-ascent blocks from the ordinary exponent words; checks the residual identity, telescoping sum, cancellation, exact denominator identity, and all-zero case on small positive-gap compositions; proves every finite endpoint by integer signs; and verifies the exact tail constants by `Fraction`. Its checks use explicit exceptions, so Python optimization does not remove them. It refuses to overwrite an existing output.

The first independent run completed before reading the author's checker. Its core endpoint algorithm and ordinary-word reconstruction were written independently. The author's generator also uses a cursor, so this is independently implemented arithmetic rather than a claim of wholly different algorithmic design. The author additionally certifies direct-power endpoints from Decimal proposals. The completed comparison uses a compatible byte serialization solely to compare exact endpoint-stream hashes, without importing or executing the author's code.

The [author note](multi_defect_note_original.txt), [author checker](multi_defect_check.py), and [author JSON](multi_defect_check.json) have now all been reviewed. **No mathematical blocker was found.** Their endpoint totals, minima, tail constants, and entire exact endpoint streams match the independent implementation. Each binary record consists of `(p,T,s,Delta,B)` in that order, encoding each nonnegative integer as a four-byte big-endian byte length followed by its big-endian bytes. The three matching SHA-256 values are:

| `a` | Complete ordered endpoint-stream SHA-256 |
|---:|---|
| 0 | `67afcd3042d337e7f4db5a5827c4d80a217d4f014001fa08d3a33ada57866650` |
| 1 | `4c554e1119a799c66250b03a6727408a70d91e8ef8641c550c31c874bfcd6c0a` |
| 2 | `1be6e10fa124452668d7d119ebf7de7b74b70c5e3027d823734654d3678f022f` |

The independent small-word audit covers every nonnegative defect vector with `p<=10` and positive gap. The following counts agree with the author's output:

| `a` | All words, including `T=0` | Positive-defect words meeting span hypothesis | Positive-defect words with at most two positive entries |
|---:|---:|---:|---:|
| 0 | 1,482 | 1,444 | 642 |
| 1 | 1,482 | 1,444 | 642 |
| 2 | 4,461 | 4,172 | 1,138 |

There are ten all-zero words per template in this range. The independent algebra checks use a selected longest-zero-run rotation rather than reproducing all 69,693 rotated checks in the author's implementation; the agreement claims above concern the shared count categories and independently derived identities, not an assertion that both programs perform identical operations.

## 7. Supplementary note claims and fixed scope witness

The note's location congruence was separately derived from the full closure numerator. If a prime `l>=5` divides `h`, then `A=b` modulo `l` and

\[
 W\equiv J A^{p-1}3^T\sum_{i=0}^{p-1}(2/3)^{S_{i+1}}\pmod l.
\]

For `l` not dividing `J` and `(2/3)^T=1`, integer closure requires that sum to vanish. For `l=5`, `2/3=-1`; in the third row `h=7*233` and the `7` factor divides `J`, while `2/3=156 mod233` has order exactly `232`. The current independent source verifies that modular residue and order. This remains part of the original closure obstruction, not a new independent Smith-form condition.

The note's arbitrarily-many-defect small-gap family is also valid. If `eta=log(b/A)/log(3/2)` were rational, clearing its denominator would force the two exponents in a prime-power equality to vanish, which would require `d0=q`, contrary to the templates. Thus `eta` is irrational. The exact comparisons `2^23<3^15` and `2^55<3^35` imply `eta<3/4`. Along a subsequence with `{p eta}->0+`, the word with `floor(p eta)` consecutive ones and the remaining zeros is covered, has unbounded support count, positive gap tending to zero, and is primitive as a cyclic block word because it has exactly two symbol transitions. This does not claim that arbitrary arrangements are excluded or invoke primitivity as a hypothesis of the exclusion theorem.

The supplied spread witness `a=0,p=284,T=119`, with `t_i=floor((i+1)119/284)-floor(i119/284)`, was reconstructed and audited independently without searching for another witness. Its longest zero run is `2`, whereas the theorem requires `71`. At all `119` defect-start rotations, the compressed `F` exceeds `Delta`; the minimum occurs at start `105`, span `282`, and has ratio approximately `1.895278213`. Every residual fails divisibility, `gcd(Delta,7)=1`, and the full reduced denominator equals `Delta=2^1539-3^971>1`. All exact integers agree with the author report. This demonstrates the boundary of this magnitude argument, not an integer-cycle example or a general impossibility theorem.

The `16` supplied positive rational words were replayed independently, state by state, for **1,365 ordinary steps**, including the `971`-step spread witness. Every binary valuation, positive odd numerator, common denominator, boundary ternary label, and exact return closure passes. The value `1,481` is not the replay-step total; the corrected note and current source both use `1,365`.

## 8. Reproduction and source binding

Run from the shared workspace root, using a fresh output name:

```sh
python a11-cycle-study-20261205/extension6/multi_defect_independent_check.py \
  --author-json a11-cycle-study-20261205/extension6/multi_defect_check.json \
  --author-source a11-cycle-study-20261205/extension6/multi_defect_check.py \
  --author-note a11-cycle-study-20261205/extension6/multi_defect_note.md \
  --output a11-cycle-study-20261205/extension6/multi_defect_independent_reproduced.json
```

The final run completed successfully with exit code `0`; all comparison flags are true. Its measured core runtime was about `4.09` seconds in the supplied Python 3.14.6 environment. No author source was executed or imported. The run records these exact source/input digests:

| Artifact | SHA-256 |
|---|---|
| [Independent source](multi_defect_independent_check.py) | `6257e9e144f0b500b37411982fd2860c68d2e4fcd14c81c7f7e49b418fd6c278` |
| [Author source](multi_defect_check.py) | `ec28991fec13c0fa0c5b502af89b284b180fc8f13387aa1e73c0f01bb2364082` |
| [Author JSON](multi_defect_check.json) | `96b5046610e0ceb96488488f5af3ca590cc8076f3e67083a5b1b10153953f95a` |
| [Author original note](multi_defect_note_original.txt) | `00b4805efc04fdeeab44bc7af0e7ab19e69b4b830c3bfe74bb6efa96f985eb04` |
| [Frozen extension-five proof](../extension5/adaptive_proof_note.md) | `22477851228bdfed353933c5e42ab60e98d724dd77427a8ca8cf5565c44d1b43` |

The live manuscript is being edited by the parent agent. This review does not freeze that whole file: the additional bilingual manuscript review hashes just the new subsection through the line before the following all-moduli subsection. No author, frozen proof, or publication source was edited by this reviewer.
