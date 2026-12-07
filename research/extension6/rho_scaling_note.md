# Strict rational ρ exclusions and height scaling / 严格有理 ρ 排除与高度尺度

Publication adaptation, 7 December 2026, of the independent extension-six audit. The original audit files remain unchanged; this copy adapts links, reproduction commands and provenance bindings while retaining the mathematical proof and checks. The publication sources have since received authorized edits. / 2026 年 12 月 7 日发布适配版。原独立审计文件保持不变；本副本仅适配链接、复现命令与来源绑定，保留数学证明与检查。出版源码其后已有授权修改。

Documented mathematical sources (current reference links; historical hashes below): [English manuscript, `cor:jointheight` and its joint-envelope proof](../../paper/main_en.tex), and [publication README, low-valuation exclusions](../../README.md#explicit-gap-exclusions-for-the-low-valuation-layers). Companion files: [stdlib rational checker](rho_scaling_check.py), [exact results and SHA-256 bindings](rho_scaling_check.json). The universal claims below follow from the integral/series proofs; the finite computations verify their instances and the explicitly bounded equality calculation.

**The theorem / 定理.** A complete return starts at an odd `u≡3 (mod 4)`, follows the full exponent-one run of the odd Collatz map, then its entire intervening `1 (mod 4)` bridge to the next boundary. Let a hypothetical nontrivial positive integer cycle have `p` such returns, `Q` ordinary odd steps, total binary exponent `D`, shifted boundaries `z_i=u_i+1`, `Z=min z_i`, `a*=min v_3(z_i)`, and

\[
 \rho=\frac{D\log2-Q\log3}{D-Q}>0.
\]

Fix `a∈{0,1,2}`, assume `a*≥a` and `Z≥N≥4`, and use `(b,t)=(1/2,1),(3/4,2),(63/64,5)`, respectively. There is **no bound on `p`**. Put

\[
 R(N)=\frac{-\log(1-b/N)}t,\quad
 L(N)=\frac{b(2N+b)}{2tN^2},\quad
 U(N)=\frac{b(2N-b)}{2tN(N-b)},\quad
 C(N)=\frac b{t(N-b)}.
 \tag{1}
\]

The cited corollary gives `ρ≤R(N)`, and the following chain is strict:

\[
 \boxed{L(N)<R(N)<U(N)<C(N).}\tag{2}
\]

Consequently **`ρ≥U(N)` excludes every such integer cycle, including the exact equality endpoint `ρ=U(N)`**. The sufficient rational cutoff is smaller than the previous simpler cutoff `C`. It is not an equivalence: `ρ<U` does not establish existence, and `ρ≥L` is not an exclusion supplied by this sandwich. Here `L` bounds the *threshold* `R`, not the cycle's `ρ`. The equality audit below further proves `ρ<R(N)` for these three integer layers, so `ρ≥R(N)` is also excluded; the rational criterion still misses the interval `[R,U)`.

中文：在上述高度与赋值假设下，(2) 的每个比较都严格成立；因此 `ρ≥U(N)`（包含等号）足以排除所有返回数的周期。它是充分条件，不是充要条件。`L` 是对数阈值的下界，并非周期间隙的下界；不能从 `ρ≥L` 推出排除。下文的等号分析进一步给出整数周期必须满足 `ρ<R(N)`，但仍未排除全部小正间隙。

| Layer / 赋值层 (`a*=a`, also `a*≥a`) | Strict lower `L(N)` | New sufficient exclusion `ρ≥U(N)` | Previous `C(N)` |
|---|---:|---:|---:|
| 0 | `(4N+1)/(8N²)` | **`(4N−1)/[4N(2N−1)]`** | `1/(2N−1)` |
| 1 | `3(8N+3)/(64N²)` | **`3(8N−3)/[16N(4N−3)]`** | `3/(8N−6)` |
| 2 | `63(128N+63)/(40960N²)` | **`63(128N−63)/[640N(64N−63)]`** | `63/(320N−315)` |

The rows are nested valuation assumptions; their candidate domains must not be added. / 各行的赋值假设嵌套，不能将候选域相加。

**Proof and quantified strictness / 证明与严格余量.** For `0<x<1`, integrate the geometric identity:

\[
 F(x):=-\log(1-x)=x+\int_0^x\frac{s}{1-s}\,ds.
\]

For every `0<s<x`, `s<s/(1−s)<s/(1−x)`. Integration therefore proves, strictly,

\[
 x+\frac{x^2}{2}<F(x)<x+\frac{x^2}{2(1-x)}.
 \tag{3}
\]

Thus the proposed first-two-term sandwich is valid. Equality is impossible for every positive `x`; it appears only at the excluded limiting point `x=0`. Substitute `x=b/N`, divide by `t`, and compare rational expressions to obtain (2), with exact gaps

\[
 U-L=\frac{b^3}{2tN^2(N-b)},\qquad
 C-U=\frac{b^2}{2tN(N-b)},\qquad
 \frac{C-U}{C}=\frac b{2N}.\tag{4}
\]

Both sides' errors can also be bounded without evaluating a logarithm:

\[
 \frac{x^3}{3t}<R-L<\frac{x^3}{3t(1-x)},\qquad
 \frac{x^3}{6t(1-x)}<U-R<\frac{x^3}{6t(1-x)^2}.\tag{5}
\]

Indeed, multiply these errors by `t` and use the exact positive integrals

\[
 t(R-L)=\int_0^x\frac{s^2}{1-s}\,ds,\qquad
 t(U-R)=\int_0^x\frac{s(x-s)}{(1-x)(1-s)}\,ds.
\]

Bounding `1/(1−s)` strictly between `1` and `1/(1−x)` proves (5). In particular, `C−U~b²/(2tN²)` while `U−R~b³/(6tN³)` as `N→∞`: the new rational excess is cubic instead of the old quadratic excess. These conclusions are integral identities, not fits to numerical data.

中文：几何恒等式积分后得到 (3)；积分区间内部的不等式严格，故不存在正 `x` 的等号。精确差值 (4) 和正积分余项 (5) 量化了改进：旧阈值减去新阈值为二阶量，新阈值高于对数阈值仅为三阶量。证明不依赖数值拟合。

**Which other equalities can occur? / 其余等号是否可能？** The corollary alone states a weak inequality `ρ≤R(N)`; that statement by itself does not exclude `ρ=R(N)`. For these three layers its underlying joint-envelope proof gives more. Write the bridge resource as `t_i`, its offset as `B_i`, and `f_a(z)=−log(1−b_a/z)/t_a`. Then

\[
 \rho=\frac{\sum_i[-\log(1-B_i/z_{i+1})]}{\sum_i t_i}
 \le\frac{\sum_i t_i f_a(z_{i+1})}{\sum_i t_i}
 \le f_a(Z).
\]

All weights are positive and `f_a` is strictly decreasing. Equality forces every boundary to equal `Z` and every bridge to attain the local joint envelope. The attaining bridge is unique in each row. Here is a finite certificate plus an analytic argument for that uniqueness:

* The paper proves strict offset caps `B<C_a`, with `C_a=2,3/2,9/8`. Its tail starts at `T_a=7,6,6`. For every `t_i≥T_a` and `v∈[0,1/4]`,
  `B_i/[t_i(1−B_i v)] < C_a/[T_a(1−C_a v)] ≤ b_a/[t_a(1−b_a v)]`.
  The last comparison follows from its two rational endpoints, since its numerator after multiplication by positive denominators is affine in `v`. Thus every tail bridge is strict at every finite height.
* For smaller resources, enumerate **all** compositions of `t_i` and replace each part `d` by exponent `d+1`. Starting at `H=s=0`, each exponent `k` simultaneously updates `H←3H+(2^(k−1)−1)2^s`, `s←s+k`; then `B=H/2^(s−1)`. The checker reconstructs these integers. Counts of all/eligible words are `63/63`, `31/10`, `31/1`. Among those satisfying `3^a|H`, the only words whose two derivative comparisons both attain equality are `(2)`, `(3)`, `(2,5)`. Every other nonnegative affine comparison is positive on an interval, so integration gives a strict joint inequality.

For a constant boundary on one of these bridges, the affine identity requires

\[
 z=\frac{b}{1-A_\ell},\qquad A_\ell=\frac{3^{\ell+r}}{2^{\ell+s}},\qquad \ell\ge1.
\]

| Layer | Equality bridge; `(r,s)` | All possibilities with `z≥4` |
|---|---|---|
| 0 | `(2)`; `(1,2)` | None: `A_1=9/8>1` and `A_(ell+1)/A_ell=3/2`. |
| 1 | `(3)`; `(1,3)` | Only `ell=2`, `z=24/5`; at `ell=1`, `z=12/7<4`; at `ell≥3`, `A_ell>1`. |
| 2 | `(2,5)`; `(2,7)` | Only `ell=6`, `z=8064/1631=1152/233`; for `ell≤5`, `z≤4032/1909<4`; at `ell≥7`, `A_ell>1`. |

The two remaining heights are nonintegral. Hence every integer cycle in these layers has **`ρ<R(Z)≤R(N)`**, and likewise `Z<H(ρ)` for the height envelope below. The two displayed fractional heights do give equality for abstract positive rational cycles with the indicated repeated block. They illustrate why a sharp local/rational envelope is not an integer existence theorem. No verified-height input or return-count cutoff is used in this equality classification; it uses the joint bridge theorem and exact affine identities.

中文：仅凭原推论的 `≤` 不能排除对数阈值上的等号。追踪证明可知，等号要求所有边界相同、每座桥都是唯一极值桥。无穷桥尾由严格解析界排除，小资源按全部有序分拆精确枚举。固定边界方程只留下 `24/5`、`1152/233` 两个有理高度，均非整数，因此整数情形实际严格。该等号分类不使用高度验证，也不限制返回数。

**Correct scaling statement / 正确的尺度结论.** Set `y=tρ>0`. The joint-height envelope and its strict elementary bounds are

\[
 H(\rho)=\frac b{1-e^{-t\rho}},\qquad
 \frac b{t\rho}<H(\rho)<\frac b{t\rho}+b.
 \tag{6}
\]

The left inequality follows from `1−e^(−y)<y`; the right from `e^y>1+y`. Taylor's integral remainder is explicit:

\[
 1-e^{-y}=y-\frac{y^2}{2}+E(y),\qquad
 E(y)=\frac12\int_0^y(y-s)^2e^{-s}\,ds,\qquad 0<E(y)<\frac{y^3}{6}.
\]

Thus `1−e^(−y)=y−y²/2+O(y³)`, and inversion gives

\[
 H(\rho)=\frac b{t\rho}+\frac b2+O(\rho),\quad
 H(\rho)\sim\frac b{t\rho},\quad
 R(N)=\frac b{tN}+\frac{b^2}{2tN^2}+O(N^{-3}).\tag{7}
\]

The leading constants `b/t` are exactly `1/2`, `3/8`, `63/320`. Thus the *critical height envelope*, or verification height needed by this particular gap filter, scales as `b/(tρ)`. The hypotheses give only `Z≤H(ρ)` (strict for these integer layers), **not `Z~b/(tρ)` for hypothetical cycles**. Along any hypothetical sequence with `ρ→0+`, they imply `limsup ρZ≤b/t`; there is no matching lower bound on `Z` here. They also give no uniform exclusion as `ρ→0+` at a fixed verified height.

中文：`1/ρ` 渐近式属于上包络 `H` 或这一方法所需的临界验证高度，不能将它直接写成假想周期实际最小高度 `Z` 的渐近等式。这里只得到上界及 `limsup ρZ≤b/t`，没有相应下界。固定高度验证无法通过这一公式覆盖任意小正间隙。

**Exact evaluation at the two evidence heights / 两个证据高度的精确计算.** We use the requested conservative values

\[
 N_{32}=4294967296,\qquad N_{71}=2361183241434822606848.
\]

Every table entry is a **closed outward-rounded rational interval**, written `[c,d]·10^e`; it is not a floating-point decision. The JSON supplies reduced exact fractions for `L,U,C,C−U,U−L`, exact rational log enclosures, and 60-place directed scientific enclosures. For example,

\[
 U_0(N_{32})=\frac{17179869183}{147573952572496543744},\quad
 U_0(N_{71})=\frac{9444732965739290427391}{44601490397061246283061991812330983721533440}.
\]

| `N` | `a` | New cutoff `U` | Exact improvement `C−U`, enclosed | Remaining excess `U−R`, enclosed |
|---|---:|---|---|---|
| `2^32` | 0 | `[1.164153218337110,1.164153218337111]·10^−10` | `[6.776263578823,6.776263578824]·10^−21` | `[2.629536351195,2.629536351196]·10^−31` |
| `2^32` | 1 | `[8.731149137782440,8.731149137782441]·10^−11` | `[7.623296526619,7.623296526620]·10^−21` | `[4.437342593030,4.437342593031]·10^−31` |
| `2^32` | 2 | `[4.583853297460851,4.583853297460852]·10^−11` | `[5.252927763160,5.252927763161]·10^−21` | `[4.013108374747,4.013108374748]·10^−31` |
| `2^71` | 0 | `[2.117582368135750,2.117582368135751]·10^−22` | `[2.242077542919,2.242077542920]·10^−44` | `[1.582594624293,1.582594624294]·10^−66` |
| `2^71` | 1 | `[1.588186776101813,1.588186776101814]·10^−22` | `[2.522337235784,2.522337235785]·10^−44` | `[2.670628428494,2.670628428495]·10^−66` |
| `2^71` | 2 | `[8.337980574534518,8.337980574534519]·10^−23` | `[1.738048001532,1.738048001533]·10^−44` | `[2.415301745731,2.415301745732]·10^−66` |

At `2^71`, `C` and `U` agree at the displayed precision; their strictly positive exact difference above proves the improvement. The relative decrease is exactly `b/(2N)`, so it is about `5.82·10^−11, 8.73·10^−11, 1.15·10^−10` at `2^32`, and `1.06·10^−22, 1.59·10^−22, 2.08·10^−22` at `2^71`. To exclude using a rounded display, use its **upper** endpoint or the exact fraction, never a rounded-down approximation.

中文：表中每个十进制端点都由整数向外取整产生，判定采用精确分数。`2^71` 时新旧阈值的差在普通显示位数之外，但严格为正。若使用表格数值作为充分阈值，应取上端点，不能用向下舍入值。

**Evidence scope / 证据范围.** The analytic theorem is conditional on `Z≥N`. For `N=2^32`, the publication supplies two completed local descent computations and a comparison of their saved records. For `N=2^71`, it additionally invokes Bařina's published external verification; that is an external assumption of this column. This audit does **not** rerun either large computation. The fact that `Z` is one more than the least odd member makes these verified heights legitimate conservative inputs. Integer congruences could tighten the effective height further; the table evaluates exactly the requested `N`.

There is no `p` restriction in the present high-`ρ` exclusion. The earlier `p≤26` local and `p≤81` external-height results separately cover every positive gap; they are not needed to derive (1)–(7). Unrestricted words with unbounded `p` and arbitrarily small positive `ρ` remain open. Neither finite candidate domains nor rational equality examples resolve integer closure.

中文：解析结论依赖明确的 `Z≥N` 输入。本地 `2^32` 高度来自已完成的两套下降计算；`2^71` 列另依赖已发表的外部验证。本核验器没有重跑这些大型计算。当前大间隙排除不限制 `p`；既有 `p≤26/81` 的全正间隙结论是另外的结果。对任意字、无界返回数和任意小正间隙的整体整数排除仍然开放。

**Reproduction and hashes / 复现与哈希.** From the publication repository root, with Python 3.9+ and no third-party packages:

```sh
python3 research/extension6/rho_scaling_check.py
python3 research/extension6/rho_scaling_check.py --check
python3 -O research/extension6/rho_scaling_check.py --check
```

The second command regenerates in memory and checks the saved JSON byte for byte. The checker uses `Fraction`, integer powers and directed floor/ceiling only. It verifies the three explicit formulas, exact differences, strict remainder bounds, two requested heights, sanity cases `N=4,9/2`, all `125` small bridge words (`74` eligible), and the fixed-boundary equality cases. The bridge tail and all-real-`N` claims rely on the proofs above, not finite testing.

Its logarithms have two independent exact series enclosures. With `0<x<1`,

\[
 S_m=\sum_{k=1}^m\frac{x^k}{k},\qquad
 0<F(x)-S_m=\int_0^x\frac{s^m}{1-s}\,ds
 <\frac{x^{m+1}}{(m+1)(1-x)}.
\]

Also set `r=x/(2−x)` and integrate `2/(1−r²)` geometrically:

\[
 F(x)=2\sum_{j=0}^{m-1}\frac{r^{2j+1}}{2j+1}+E_m,\qquad
 0<E_m<\frac{2r^{2m+1}}{(2m+1)(1-r^2)}.
\]

The checker intersects these proved intervals, using `m=12` in each, then rounds outward. All strict comparisons are decided with exact rationals, including the tiny `U−R` at `2^71`.

Historical source SHA-256 values from the original independent audit (provenance only; the adapted checker does not require the mutable current source files to retain these hashes):

```text
main_en.tex  1db5a693c498377c1eed8e94088bcf6ac74be85b0baefede8131a74e5d852e7b
README.md    d2421df8a85fa4b142223482fe22ee543acb41505acce7e7d1d1797b04f560df
```

The adapted checker's `INPUT_HASHES` binds **only this adapted note**. Its JSON also records its own current code hash and the historical source hashes as provenance. It does not hash the mutable manuscript or README as live inputs; the separate scoped manuscript review binds the three reviewed excerpts. Thus this certificate checks the documented mathematics and finite rational calculations, not all current publication content. The publication subsection conservatively states `ρ≤R<U` and does not adopt the separate logarithmic-endpoint refinement proved in this note.

The original audit artifacts can be identified without relying on their old workspace location:

```text
original note     704d5d647453dd26c7180b2ad90112b1bd4ea44896664b4eba9bfff0e740f8df
original checker  c167f36aee6034a7594595d9a811bfae0aaee9f6664e15c059d37ff17671aab5
original JSON     c5f480485d9e564230b8c82d6ed498b80fb38411aae5c91c6261a89768c4e769
```

The adapted JSON's `payload_sha256_without_this_field` hashes the sorted, compact UTF-8 JSON before that field is added; the command prints the separate whole-file JSON SHA-256. This note does not embed its own or the adapted checker's hash, so there is no circular binding. / 适配核验器只固定本说明的哈希，JSON 另记录当前程序自身哈希；旧源码哈希仅作为历史来源信息，不要求可变论文和 README 保持旧内容。出版段落由另行定点审阅的段落哈希绑定。本证书不验证整篇当前出版内容。说明不包含自身或适配程序哈希，载荷哈希也不包含自身字段，避免循环绑定。
