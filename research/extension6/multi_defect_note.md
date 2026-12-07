# Fixed-bridge cycles with many ascent defects: a concentrated-support exclusion

Publication copy: Markdown links are adjusted; command blocks are retained as historical instructions. Use the [README reproduction runner](README.md#reproduce-from-the-repository-root) for this publication checkout. The original bytes are preserved in the [sixth-extension archive](../../artifacts/A11_extension6_addendum.zip). Recorded original-note hashes refer to [the byte-identical original note](multi_defect_note_original.txt).

Research working note, 2026-12-07. This note and its accompanying program/results are new extension6 files. No paper or frozen5 file was edited by this investigation. This is a scoped result, not a proof excluding all low-valuation integer Collatz cycles.

Inputs read: [extension5 adaptive proof note](../extension5/adaptive_proof_note.md), especially its one-defect identity and its stated multi-defect limitation; [English paper](../../paper/main_en.tex), ordinary/complete-return closure and Sections 8–9 (source lines 84–181 and 618–729). The specialization of Laurent's logarithmic bound below is taken from the previously checked input there. No new literature-priority claim or independent audit of Laurent's original paper is made.

The exact checks are in [multi_defect_check.py](multi_defect_check.py), with the executed [JSON result](multi_defect_check.json). The program finished successfully in 173.188 seconds. It refuses existing output files and refuses Python `-O`.

## 1. New scoped theorem

Use one of the three rows:

| Boundary valuation a | Base ascent ell | Fixed bridge | A=3^q | b=2^d0 | J | h=b−A | j=J with all factors 2 and 3 removed |
|---:|---:|---|---:|---:|---:|---:|---:|
| 0 | 1 | (2,2) | 27 | 32 | 7 | 5 | 7 |
| 1 | 2 | (3) | 27 | 32 | 6 | 5 | 1 |
| 2 | 6 | (2,5) | 6561 | 8192 | 2016 | 1631 | 7 |

At return i, replace ell by ell+t_i, where t_i≥0 is an integer. Thus

\[
 A_i=A3^{t_i},\qquad b_i=b2^{t_i},\qquad J_i=J2^{t_i},
 \qquad b_i y_{i+1}=A_i y_i+J_i.
\]

Put p=number of returns, T=Σt_i, and

\[
 \Delta=b^p2^T-A^p3^T>0,
 \quad \delta=\log\frac{b^p2^T}{A^p3^T}>0.
\]

**Theorem (quarter-circle base-run exclusion).** No positive integer complete-return cycle in these three families can contain a cyclic run of at least ceil(p/4) consecutive indices with t_i=0. Equivalently, if all positive defects fit inside an arc of s≤floor(3p/4) consecutive blocks, integer closure is impossible. The theorem allows arbitrary defect magnitudes and arbitrarily many positive defects inside that arc, has no upper bound on p, and has no lower bound on the positive gap δ or ρ.

The all-base word T=0 is also excluded, separately. Consequently **every word with at most two positive defects is excluded for every p**.

The infinite tail is analytic using the existing Laurent input; the finite front consists of 24,568 exact endpoint inequalities, all strict, with no exceptional remainder case. This is a computationally assisted theorem, not a formal proof-kernel verification.

## 2. Exact many-defect identity and the denominator information it retains

Let v_i=h y_i−J. Direct substitution gives

\[
 b_i v_{i+1}=A_i v_i+R_i,
 \qquad R_i=JA(3^{t_i}-2^{t_i}).                       \tag{1}
\]

Write the ordinary affine closure numerator and its residual analogue as

\[
 W=\sum_iJ_i\Bigl(\prod_{j<i}b_j\Bigr)
                 \Bigl(\prod_{j>i}A_j\Bigr),
\]
\[
 E=\sum_iR_i\Bigl(\prod_{j<i}b_j\Bigr)
                 \Bigl(\prod_{j>i}A_j\Bigr).
\]

Then

\[
 \Delta y_0=W,\qquad \Delta v_0=E,\qquad
 \boxed{hW=J\Delta+E}.                              \tag{2}
\]

In particular, integer closure requires Δ|E. More exactly, if the common reduced denominator is d=Δ/gcd(Δ,W), then

\[
 \boxed{\frac d{\gcd(d,h)}=
              \frac\Delta{\gcd(\Delta,E)}}.         \tag{3}
\]

**Proof.** The recurrences compose to the first two identities. In the third, take gcd with Δ. If g=gcd(Δ,W), write Δ=gd and W=gw with gcd(d,w)=1. Then

\[
 \gcd(\Delta,E)=\gcd(\Delta,hW)
               =g\gcd(d,h),
\]

which gives (3). No assumption on the number or locations of defects enters.

Equation (3) does **not** silently identify residual divisibility with integer closure. If Δ|E, the denominator may still be a divisor of h. An exact full criterion at the selected boundary is

\[
 \Delta\mid E\quad\hbox{and}\quad
 J+E/\Delta\equiv0\pmod h.                         \tag{4}
\]

If gcd(Δ,h)=1, the second condition follows from (3), and residual divisibility is sufficient. For T=0, E=0 and all boundaries equal J/h. The three reduced denominators are 5, 5, and 233. This is a concrete reason not to discard the h-factor in (3).

## 3. Support compression and cancellation of the invertible factors

Assume T>0. Choose a cyclic cut so that the word consists of r=p−s base blocks followed by a span (t_0,…,t_{s−1}) containing every positive defect; its endpoints may be taken positive. Let

\[
 P_i=\sum_{j<i}t_j,
\]
\[
 F=\sum_{i=0}^{s-1}(3^{t_i}-2^{t_i})
         b^i A^{s-1-i}2^{P_i}3^{T-P_i-t_i}.          \tag{5}
\]

The initial base run contributes no residual, so

\[
 E=b^rJA F.                                        \tag{6}
\]

Because Δ is prime to 6, the factors b^r, A, and every factor 2 or 3 in J are invertible modulo Δ. With j as in the table, this gives the strengthened necessary condition and exact denominator identity

\[
 \boxed{\Delta\mid jF},\qquad
 \boxed{\frac d{\gcd(d,h)}=
                 \frac\Delta{\gcd(\Delta,jF)}}.    \tag{7}
\]

The cancellation is material: using JA F instead of jF unnecessarily enlarges the residual by 27, 162, or 1,889,568, respectively. For positive endpoints of the span, F itself is prime to 6: only its first summand is odd, and only its last summand is nonzero modulo 3.

A still sharper per-word size test is obtained by cancelling gcd(Δ,j): integer closure requires

\[
 \frac\Delta{\gcd(\Delta,j)}\mid F.
\]

The uniform theorem below only needs the simpler consequence Δ≤jF.

**Support bound.** For every such span,

\[
 \boxed{0<F\le b^{s-1}(3^T-2^T)}.                 \tag{8}
\]

To prove it, set x=2/3 and c=b/A>1. Divide (5) by A^(s−1)3^T:

\[
 \frac F{A^{s-1}3^T}
 =\sum_{i=0}^{s-1}c^i x^{P_i}(1-x^{t_i})
 \le c^{s-1}\sum_{i=0}^{s-1}(x^{P_i}-x^{P_i+t_i})
 =c^{s-1}(1-x^T).
\]

The final sum telescopes even when several t_i vanish. Multiplication proves (8). Thus integer closure would force

\[
 \Delta\le j b^{s-1}(3^T-2^T),                    \tag{9}
\]
\[
 \boxed{\delta<j A^{-p}b^{s-1}}.                 \tag{10}
\]

Indeed, after dividing (9) by A^p3^T,

\[
 e^\delta-1\le j A^{-p}b^{s-1}
                     (1-(2/3)^T)<j A^{-p}b^{s-1},
\]

and δ<e^δ−1. This bound depends on the span, not on how many defects it contains or how their total T is distributed.

Combining (10) with the logarithmic lower bound used below yields a useful necessary location inequality for **any** span of a hypothetical integer word:

\[
 \boxed{s>1+
 \frac{p\log A-\log j-28L(p)^2}{\log b}},
 \quad L(p)=\max\{\log(36p)+19/50,10\}.            \tag{11}
\]

The inequality is strict: the lower bound on log δ is strict and its upper bound from (10) is strict. It does not exclude spread-out defects by itself.

## 4. Analytic proof of the infinite tail p≥8192

For each row A<b<3A/2. Hence Δ>0 implies T<p. In the notation of the paper,

\[
 Q=qp+T<9p,\qquad D=d_0p+T<3Q.
\]

The previously verified Laurent specialization therefore applies:

\[
 \log\delta>-28\max\{\log(4Q)+19/50,10\}^2
            \ge-28L(p)^2.                        \tag{12}
\]

Assume s≤3p/4. Since j<b, (10) gives

\[
 \log\delta<\log(j/b)-p(\log A-\tfrac34\log b)
             <-\tfrac58p.                       \tag{13}
\]

For completeness, the elementary bounds log 3>13/12 and log 2<7/10 prove the final comparison. In the first two rows,

\[
 \log A-\tfrac34\log b
 =3\log3-\tfrac{15}4\log2>\tfrac58.
\]

For the third row the corresponding lower bound is

\[
 8\cdot\tfrac{13}{12}-\tfrac{39}4\cdot\tfrac7{10}
 =\tfrac{221}{120}>\tfrac58.
\]

The logarithm estimates can be checked without floating point. The positive series

\[
 \log\frac{1+x}{1-x}=2\sum_{n\ge0}\frac{x^{2n+1}}{2n+1}
\]

at x=1/2 gives log 3>2(1/2+(1/2)^3/3)=13/12. At x=1/3, bounding the tail from n=2 by replacing all denominators with 5 gives log 2<1123/1620<7/10. Also e²>1+2+2²/2+2³/6=19/3>6, so log 36<4.

Equations (12)–(13) require

\[
 \tfrac58p<28L(p)^2.                             \tag{14}
\]

At p_0=8192=2^13,

\[
 L(p_0)<4+13\cdot\tfrac7{10}+\tfrac{19}{50}
       =\tfrac{337}{25}=:L_0,
\]
\[
 \tfrac58p_0-28L_0^2
 =\boxed{\tfrac{20068}{625}}>0.                  \tag{15}
\]

For the logarithmic branch of the right side of (14), its derivative is

\[
 \frac{56(\log(36p)+19/50)}p.
\]

The ratio (log(36p)+19/50)/p decreases for p≥p_0. Thus the derivative is smaller than

\[
 \frac{56L_0}{p_0}
 =\boxed{\tfrac{2359}{25600}}<\tfrac58.          \tag{16}
\]

The constant branch has derivative zero. Consequently (14) fails for every real p≥8192. This is an analytic exclusion of the entire tail, not sampled evidence there.

## 5. Exact finite front and its independent arithmetic checks

For each p<8192, let T_max be the largest nonnegative integer with

\[
 b^p2^{T_{\max}}>A^p3^{T_{\max}},\qquad
 b^p2^{T_{\max}+1}<A^p3^{T_{\max}+1}.             \tag{17}
\]

Only p≥2 can have T_max>0. Let s_0=floor(3p/4). The finite computation checks

\[
 b^p2^{T_{\max}}-A^p3^{T_{\max}}
 >j b^{s_0-1}(3^{T_{\max}}-2^{T_{\max}}).         \tag{18}
\]

These finitely many inequalities exclude every permitted s≤s_0 and every positive T≤T_max. To see the latter, set X=(3/2)^T. For fixed p and s_0,

\[
 \frac\Delta{j b^{s_0-1}(3^T-2^T)}
 =\frac{b^p-A^pX}{j b^{s_0-1}(X-1)}
\]

has derivative

\[
 \frac{A^p-b^p}{j b^{s_0-1}(X-1)^2}<0.
\]

Thus the largest T is the worst endpoint. Since b>1, the largest s is likewise the worst support bound. No enumeration of all compositions of T is needed to certify this finite front.

Executed exact results:

| a | Nonempty endpoints | Positive (p,T) pairs covered by monotonicity | Minimum Δ / right side of (18) | Location (p,T,s_0) |
|---:|---:|---:|---|---|
| 0 | 8,189 | 14,054,252 | 6487/224 | (3,1,2) |
| 1 | 8,189 | 14,054,252 | 6487/32 | (3,1,2) |
| 2 | 8,190 | 18,366,606 | 267443361963083/469762048 | (4,2,3) |
| Total | 24,568 | 46,475,110 | All ratios >1 | No exceptions |

The two smaller-A rows share Δ and T_max, but their j values differ. They are recorded separately, not presented as independent number-theoretic mechanisms.

The generator advances a monotone integer cursor for T_max. The independent path uses 60-digit Decimal logarithms only to **propose** an endpoint, then certifies both inequalities in (17) using direct powers 2^(d_0p+T) and 3^(qp+T). A wrong proposal fails the exact check; no approximate positivity comparison is trusted. It also recomputes both sides of (18) directly and compares them to the cursor implementation.

For every row, all 8,191 values of p=1,…,8191 are checked, including empty T ranges. Five deliberately corrupted records are rejected: wrong endpoint T, wrong support cap, wrong Δ, wrong residual bound, and wrong affine numerator. SHA-256 digests bind the complete ordered endpoint records without storing tens of thousands of large integers in the report.

Together with the tail proof, this proves the theorem for T>0. When T=0, the explicit denominators 5,5,233 from Section 2 finish the proof.

## 6. Two defects and genuinely unbounded numbers of defects

For one positive defect, p≥2 and the zero run has length p−1≥ceil(p/4). For two positive defects and p≥3, the p−2 zero positions split into at most two cyclic runs. One therefore has length at least

\[
 \lceil(p-2)/2\rceil\ge\lceil p/4\rceil.
\]

The missing case p=2 with two defects has T≥2, contradicting T<p; p=1 with any positive defect is likewise impossible. This proves the at-most-two-defect corollary, without exceptional arrangements or a repetition argument.

The theorem also covers words with unboundedly many positive defects and arbitrarily small gap. Let

\[
 \eta=\frac{\log(b/A)}{\log(3/2)}.
\]

As in extension5, η is irrational. Moreover η<3/4: the two exact inequalities needed are 2^23<3^15 and 2^55<3^35. Choose increasing p for which {pη}→0+, set T=floor(pη), and take T consecutive defects equal to 1 followed by p−T zero defects. Then T→∞, T≤floor(3p/4), and

\[
 \delta=\log(3/2)\{p\eta\}\to0^+,
 \qquad \rho=\frac\delta{(d_0-q)p}\to0^+.
\]

These cyclic defect words are primitive: they have exactly one nonempty run of ones and one nonempty run of zeros, so they cannot be a proper cyclic repetition. Their positive rational realizations have exact ordinary exponents and boundary valuation a by the paper's closure proposition. They are noninteger by the new theorem. This exhibits the intended many-defect/tiny-gap scope without claiming a general classification.

## 7. Explicit location congruences at the lost h-primes

Let l≥5 be a prime dividing h. Modulo l, A=b is a unit. With S_i=Σ_{j<i}t_j and r=2/3 in the field modulo l,

\[
 \Delta\equiv A^p(2^T-3^T)\pmod l,
\]
\[
 \boxed{W\equiv J A^{p-1}3^T
          \sum_{i=0}^{p-1}r^{S_{i+1}}\pmod l}.    \tag{19}
\]

This follows by substituting the block data into the weighted sum defining W. If l does not divide J and r^T=1, integer closure requires the sum in (19) to vanish. This is an explicit location-sensitive version of part of the existing closure obstruction; it is not claimed to be an independent second Smith-normal-form obstruction.

For the first two rows l=5 and r=−1. If T is even, integer closure requires

\[
 \boxed{\sum_{i=0}^{p-1}(-1)^{S_{i+1}}\equiv0\pmod5}. \tag{20}
\]

Failure gives 5|d directly. Thus equal total defect T and equal Δ do not make all arrangements arithmetically interchangeable. In the third row h=7·233 and J is divisible by 7, so a bare mod-7 test loses that information. Modulo 233, r=156 has order 232; when T≡0 mod232, (19) supplies the analogous support sum. This congruence does not settle unrestricted words or replace higher prime-power checks.

## 8. A concrete obstruction to extending the same size argument to all locations

The following fixed witness shows why positivity of all residuals, unit cancellation, and trying every rotation do not suffice to prove the general statement.

Use the a=0 row, p=284, T=119, and the binary defect word

\[
 t_i=\left\lfloor\frac{(i+1)119}{284}\right\rfloor
      -\left\lfloor\frac{i119}{284}\right\rfloor,
 \qquad 0\le i<284.                              \tag{21}
\]

Exact checks show:

- Δ=2^1539−3^971>0 and gcd(Δ,7)=1.
- The word is primitive. Any proper repetition would divide both p and T, whereas gcd(284,119)=1.
- The longest zero run has length 2, so the smallest span has length 282.
- At all 119 defect-start rotations, delete the entire trailing base run and form F from (5). Every resulting F is strictly larger than Δ.
- The smallest F/Δ occurs at start index 105 with s=282 and is approximately 1.895278213. The JSON stores the exact integers and rational ratio.
- Every such F has nonzero remainder modulo Δ. Direct closure gives reduced denominator d=Δ>1; a complete exact rational replay verifies all 971 ordinary steps and their exponents.

Because gcd(Δ,j)=1 here, even the strengthened per-word condition is Δ|F. Its simple size contradiction F<Δ fails at **every** cut after maximal base-run removal, although actual divisibility still fails. The positive rational word is not an integer-cycle counterexample. It is a concrete obstruction to claiming the concentrated-support size argument proves arbitrary-location exclusion.

A prior exploratory search was explicitly bounded and stopped after finding this witness; the delivered program does not continue that search. It simply verifies (21).

## 9. Independent small tests and reproducibility

Apart from the finite endpoint proof, the checker exhausts every nonnegative defect vector with p≤10 and Δ>0 in each row. Positivity implies T<p, so the search range is complete for that stated small domain. These tests do not prove the infinite theorem; they check its algebra independently.

| a | Defect vectors, including T=0 | Rotations checked | Compressed span identities | Ordinary steps reconstructed |
|---:|---:|---:|---:|---:|
| 0 | 1,482 | 13,870 | 3,850 | 46,437 |
| 1 | 1,482 | 13,870 | 3,850 | 46,437 |
| 2 | 4,461 | 41,953 | 13,785 | 354,203 |
| Total | 7,425 | 69,693 | 21,485 | 447,077 |

For each vector the program reconstructs the ordinary `3n+1` affine numerator C directly, verifies 4W=C+Δ, and compares its reduced denominator with the complete-return formula. It checks (2), (3), (7), (8), all rotated denominators, the congruence (19), and the exact absence of integer closure in this bounded domain. It checks every available compressed span, not merely a selected one. A further 16 rational words are replayed state by state for 1,365 ordinary steps, including the dispersed witness. Exact binary exponents, common denominator, return closure, and ternary boundary labels are all checked.

The code's two endpoint paths and ordinary-step reconstruction are algorithmically independent checks inside one program. This wording does not pretend they were authored by unrelated implementers. A separate parent-run reviewer was reported to have reproduced the 24,568 endpoint count and 46,475,110 monotonic coverage count; that separate review is not needed to interpret this file's executed JSON.

Run from the shared workspace root, specifying a fresh output name:

```sh
python a11-cycle-study-20261205/extension6/multi_defect_check.py \
  --output a11-cycle-study-20261205/extension6/multi_defect_check_reproduced.json
```

The executed source SHA-256 is

```text
ec28991fec13c0fa0c5b502af89b284b180fc8f13387aa1e73c0f01bb2364082
```

The endpoint digests, per-row coverage and minimum ratios, exact tail certificates, full fixed witness, and rejected-corruption list are retained in the JSON.

## 10. Boundary of the result

The extension is from one exceptional ascent to arbitrarily many defects within a controlled arc, and in particular to all arrangements with at most two defects. It also exposes a short support-dependent congruence and the precise h-factor not determined by residual divisibility alone.

Nothing here proves all fixed-bridge words noninteger, much less all a_*=0,1,2 tiny-gap cycles with arbitrary bridges. A hypothetical surviving fixed-bridge word must avoid the quarter-circle base-run condition, satisfy the exact denominator constraints, and survive all relevant higher-prime-power closure tests. The dispersed primitive witness demonstrates that long-support residuals can exceed Δ after every useful unit cancellation, so a new estimate or new arithmetic control is required for that remaining case.
