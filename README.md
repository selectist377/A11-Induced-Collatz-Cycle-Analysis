# A11-Induced Collatz Cycle Analysis

**English** | [简体中文（完整中文版）](README_zh-CN.md)

[English paper · 26 pages](paper/main_en.pdf) · [中文论文 · 23 页](paper/main_zh.pdf) · [Verification scope](docs/VERIFICATION_SCOPE.md)

**A11-Induced Collatz Dynamics: Structural Constraints and Partial Exclusion of Nontrivial Cycles**

**A11诱导的考拉兹动力学：非平凡周期的结构约束与部分排除**

Steven Selectist Albert · Research and publication preparation, 6 December 2026

This project studies nontrivial positive integer cycles of the odd Collatz map through **complete returns** from an odd integer congruent to 3 modulo 4 to the next such integer after its entire intervening 1-modulo-4 bridge. It contains exact arithmetic identities, analytic constraints, reproducible finite certificates, and a separate algebraic Lean formalization.

**This work does not prove the Collatz conjecture or exclude all nontrivial positive integer cycles.** The unresolved part includes unrestricted full-return count, low boundary 3-adic valuations, and arbitrarily small positive normalized logarithmic gap. A rational closed orbit is not an integer counterexample.

The earlier project is [A11-Induced-Collatz-Dynamics](https://github.com/selectist377/A11-Induced-Collatz-Dynamics); inherited files are pinned at commit [`8171a4c`](https://github.com/selectist377/A11-Induced-Collatz-Dynamics/tree/8171a4c8460ecf70727de6875ec72a224e09d029). Historical conditional claims are preserved as historical material and are not silently adopted as unconditional results. See [provenance](docs/PROVENANCE.md).

## Results retained from the fourth extension

Let `p` be the number of complete A11 returns in the considered cycle word, `Q` the number of ordinary odd steps, `D` their total power-of-two exponent, `δ = D log 2 − Q log 3 > 0`, and `ρ = δ/(D−Q)`. Let `a*` be the minimum boundary 3-adic valuation. The precise definitions and proofs are supplied in the papers and immutable research archive.

| Result | Coverage and dependency |
|---|---|
| No nontrivial cycle with `p ≤ 26` | All boundary valuations and every positive logarithmic gap. Uses two completed, independent local descent computations below `2^32`, exact Farey certificates, and Laurent's published two-logarithm bound. |
| No nontrivial cycle with `p ≤ 81` | The same all-gap/all-valuation conclusion, **assuming** Bařina's published verification below `2^71`. That computation was not rerun here. |
| No cycle with `a* ≥ 3` and `ρ ≥ 39κ/40` | Uses the joint bridge envelope and the explicitly inherited A3 finite-domain computation, audited by replaying its certificate coverage. Here `κ = 449/40224374652500000000000000`. |
| Exact cyclic closure | With `y_i = (u_i+1)/4`, each block obeys `2^{D_i} y_{i+1} = 3^{Q_i} y_i + J_i`. Closure requires `(2^D−3^Q) y_0 = W_0`, hence the integer divisibility condition `2^D−3^Q \| W_0`. |
| Integer-only transition restrictions | A saturated 3-adic rise forces descent; an increasing integer return forces its multiplier above 1 and constrains the next valuation. |
| Fixed-modulus limitation | Exact rational model words can evade any fixed preset finite collection of primes at arbitrarily small positive gaps. This limits that particular approach; it does not invalidate all modular methods or prove those rational models are integer cycles. |

The full-return count `p` is not the literature's number of ordinary local minima. That number is the sum of bridge lengths and can exceed `p`. Consequently the `p ≤ 81` result is not presented as an improvement over Hercher's exclusion of cycles with at most 91 ordinary local minima.

## Explicit gap exclusions for the low-valuation layers

For `a∈{0,1,2}`, the joint bridge theorem also gives a direct answer in terms of `ρ`. If a nontrivial cycle has `a*≥a` and minimum shifted boundary `Z ≥ N ≥ 4`, then its necessary condition is

`ρ ≤ R_a(N) := −log(1−b_a/N)/t_a < U_a(N) := b_a(2N−b_a)/[2t_a N(N−b_a)] < V_a(N) := b_a/[t_a(N−b_a)]`.

The explicit relaxation is `x + x²/2 < −log(1−x) < x + x²/[2(1−x)] < x/(1−x)` for `0<x<1`, applied with `x=b_a/N`. The positive logarithmic series proves each strict comparison. Thus `ρ≥U_a(N)`, including equality, already excludes every return count:

| Layer | Sharper rational exclusion threshold `U_a(N)` |
|---|---|
| `a*≥0` | `(4N−1)/[4N(2N−1)]` |
| `a*≥1` | `3(8N−3)/[16N(4N−3)]` |
| `a*≥2` | `63(128N−63)/[640N(64N−63)]` |

The upper height envelope satisfies `Z≤H_a(ρ)=b_a/(1−exp(−t_aρ))<b_a+b_a/(t_aρ)` and `lim_(ρ→0+) ρ H_a(ρ)=b_a/t_a`, with constants `1/2,3/8,63/320`. This is an envelope asymptotic, not an assertion that integer cycles attain it. The simpler numerical table below uses `V_a(N)`; the sharper value is `U_a(N)=V_a(N)(1−b_a/(2N))`.

Consequently **every return count is excluded when `ρ` is at least the exact rational threshold below**. The row for `a` applies to `a* = a` and also to higher valuations. Decimal values only illustrate the exact threshold; they are not used to decide an endpoint.

| Valuation layer | Exact excluded range | Local `N=2^32`, approximate threshold | Published `N=2^71`, approximate threshold |
|---|---|---:|---:|
| `a*=0` | `ρ ≥ 1/(2N−1)` | `1.1641532184 × 10^-10` | `2.1175823681 × 10^-22` |
| `a*=1` | `ρ ≥ 3/(8N−6)` | `8.7311491385 × 10^-11` | `1.5881867761 × 10^-22` |
| `a*=2` | `ρ ≥ 63/(320N−315)` | `4.5838532980 × 10^-11` | `8.3379805745 × 10^-23` |

The local column uses the completed descent computations; the final column additionally assumes Bařina's published height verification. Below these thresholds, the general `p≤26` or conditional `p≤81` exclusions still hold for every positive `ρ`. The three one-exception classes below are also excluded at arbitrarily small positive gaps. **No theorem here excludes all other words with unbounded `p` and small positive `ρ`.**

## New fifth-extension results

The new [proofs and reproducibility guide](research/extension5/README.md) establish the following stronger structural results.

**Three infinite classes are excluded, with no bound on the return count and no positive lower bound on the gap.** Choose a row below, let `X=(ell; bridge)`, and replace exactly one of the `p ≥ 2` copies by `Y=(ell+t; bridge)` with `t ≥ 1`. Every positive-gap cyclic word `X^(p−1)Y`, including every rotation, is nonintegral.

| Boundary valuation | Base ascent `ell` | Bridge | Base equation |
|---|---:|---|---|
| `a*=0` | 1 | `(2,2)` | `32 y' = 27 y + 7` |
| `a*=1` | 2 | `(3)` | `32 y' = 27 y + 6` |
| `a*=2` | 6 | `(2,5)` | `8192 y' = 6561 y + 2016` |

The proof eliminates the repeated part of the cyclic closure equation. Integer closure forces `Δ | R`, where `Δ=2^t b^p−3^t A^p` and `R=JA(3^t−2^t)`. Laurent's theorem excludes the complete infinite tail `p ≥ 2048`. For smaller `p`, strict monotonicity reduces the work to **6,136 exact endpoints**, covering 2,901,324 admissible parameter pairs. The single endpoint not excluded by `Δ>R` has a nonzero exact remainder. An independent implementation reconstructs the block data from ordinary Collatz steps, checks every endpoint, replays 18 rational words (33,887 odd steps), and rejects five deliberate corruptions. These classes contain primitive rational words with gaps tending to zero. This one-exception theorem does not cover arbitrary mixtures of bridges; the sixth-extension theorem below treats multiple exceptional blocks under a span condition.

**A one-bit state correction improves the cycle-height inequality.** The exceptional sharp-growth returns cannot be adjacent; their successors have ternary-free odd part at least 23. Accounting for this compensation permits the exact height shift `b=391/125` for minimum shifted height at least 1024, improving the previous `12/5`. Exact comparison with the saved certificates confirms that the general return-count bounds remain **26 and 81**. The corrected height need not decrease at every step.

**Adaptive modular tests require prime powers.** The cyclic affine matrix has Smith form `diag(1,…,1,|Δ|)`. Testing all primes alone can miss nonintegrality: a primitive complete block has `Δ=1805=5·19²`, `W=570`, and smallest detecting modulus `361`. This explains a limitation of prime-only tests without ruling out adaptive methods.

## Multiple exceptional ascents: sixth-extension theorem

The [sixth-extension proof and checks](research/extension6/README.md) strengthen the three-template result. Choose one row above and increase its ascent by integers `n_i≥0`. If all positive increases fit a cyclic span of at most `floor(3p/4)` consecutive blocks, the entire word is nonintegral. Equivalently, there are at least `ceil(p/4)` consecutive unchanged base blocks. **Every arrangement with at most two positive increases is therefore excluded for every return count and every positive gap.** Arbitrarily many increases are allowed inside the stated span.

Writing `T=Σn_i`, exact whole-cycle elimination gives the necessary condition `Δ | jF`, with `j=7,1,7` for the three rows. The explicit relaxation `F≤b^(s−1)(3^T−2^T)` implies `δ<jA^(−p)b^(s−1)` and then `log δ<−5p/8`. Laurent's lower bound excludes all `p≥8192`; the finite front consists of **24,568 exact endpoints**, covering **46,475,110 parameter pairs** by monotonicity. Two independent implementations agree on every endpoint record, with no exceptions. These pair counts are not counts of all block words.

The span condition concerns consecutive positions, not just the number of exceptional blocks. A verified primitive rational word with `p=284` and 119 dispersed increases demonstrates why the residual-size argument alone cannot cover all arrangements; it is nonintegral and is not an integer counterexample. Arbitrary mixtures of bridges and fully dispersed multi-exception words remain open.

## Evidence and reproduction

The complete historical evidence is preserved in [the fourth-extension archive](artifacts/A11_extension4_bundle_v2.zip): **72,476,451 bytes; 16,057 members**. Its SHA-256 is:

```text
bc4afcf7d4bdb35ac6db8f57f421c149b963c529526b5c4a178169283ddec8ec
```

One original JSON certificate exceeds GitHub's ordinary single-file size limit. Keeping the verified archive intact preserves it in full. [The artifact guide](artifacts/README.md) explains the saved execution reports and the distinction between checking saved evidence and repeating large computations.

With Python 3.9 or newer and no third-party Python packages:

```sh
python3 tools/unpack_evidence.py
```

This verifies the pinned archive and writes a fresh extraction to `.work/evidence/a11-cycle-study-20261205`. To rerun the independent finite-return certificate audit from that extracted directory:

```sh
python3 extension4/audit_sharp_laurent.py \
  --input extension4/sharp_laurent_records32_results.json \
  --height-input extension4/residue_descent32_results.json \
  --output fresh_sharp_audit.json
```

The audit checks 283 Farey intervals, the entire analytic tail, successful and first-failing parameter values, and six deliberately corrupted certificates. It does not rerun the full height computation. Read the extracted `EXTENSION4_README.md` for the nine short reproductions, original long-run commands, audit scopes, and source bindings.

## Formalization and manuscripts

The standalone [Lean module](lean4/A11Cycle.lean) **was compiled successfully with Lean 4.19.0**, using only its standard library; the [actual build record](verification/lean_build.json) binds the source hash and generated kernel object. It covers affine composition over a finite word, positive cyclic gap, exact closure and divisibility, bridge and template identities, the one-anomaly elimination identity, and its residual-divisibility consequence under an explicit Bézout assumption. The local run directly invoked Lean. The [GitHub Actions verification of the published research commit](https://github.com/selectist377/A11-Induced-Collatz-Cycle-Analysis/actions/runs/47759324205) also passed an actual `lake build` with Lean 4.19.0, together with the configured evidence audits and fifth- and sixth-extension reproductions. Analytic estimates, large computations, and all Collatz branch conditions are outside this formalization.

```sh
cd lean4
lake build
```

The self-contained [English paper](paper/main_en.pdf) (26 pages) and [Chinese paper](paper/main_zh.pdf) (23 pages) were actually compiled with Tectonic 0.17.0 on 2026-12-07. The [source-bound build record](verification/pdf_build.json) identifies both PDFs and their source hashes; [the paper guide](paper/README.md) gives build instructions and verification scope. This repository does not imply submission to or acceptance by arXiv or a journal.

The fifth and sixth extensions are preserved separately from the frozen fourth-extension files. To reproduce their publication checks from the repository root, choose fresh output paths:

```sh
python3 -B tools/reproduce_extension5.py --report .work/extension5-check.json
python3 -B tools/reproduce_extension6.py --report .work/extension6-check.json
```

These commands audit the stated certificates and small examples. They do not rerun the historical full-height computations. Only reviewed results and their exact verification scope are incorporated into the papers.

## 中文说明

完整的结果表、显式 ρ 放缩、复现命令、形式化范围和论文入口，见[简体中文首页](README_zh-CN.md)。

本项目研究完整 A11 返回诱导的周期结构，已有排除结果都是带有明确覆盖范围和依赖条件的部分结果。两套本地 `2^32` 下降计算均已完成；使用它们可排除完整返回数 `p≤26` 的非平凡正整数周期。引用已发表的 `2^71` 验证结果后，可排除 `p≤81`；两项结论均不限制边界三进赋值，也不要求对数间隙有正的统一下界。

第五扩展排除三种固定桥的一异常无限字族；第六扩展进一步排除所有较长上升集中于至多 `floor(3p/4)` 圈长区段的字，尤其覆盖任意位置的至多两个异常块。证明由整圈整数闭合、明确余项放缩、24,568 个独立复核端点及 Laurent 无穷尾界组成，允许返回数无界和正间隙任意小。另给出三个低赋值层关于 `ρ` 的显式有理排除阈值。一般混合桥、充分分散的多异常字和全部 `a*=0,1,2` 周期的统一排除仍然开放。

`p` 与文献中的普通局部极小值个数不是同一个量。保存的完整计算记录、短程独立复核、外部文献输入、Lean 形式化和仍然开放的问题，在论文与核验说明中分别标注。
