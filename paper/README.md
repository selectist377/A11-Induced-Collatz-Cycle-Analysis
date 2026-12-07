# A11 papers: sources, builds, and evidence

These two self-contained manuscripts are authored by **Steven Selectist Albert** and dated **2026-12-06**. The English title is *A11-Induced Collatz Dynamics: Structural Constraints and Partial Exclusion of Nontrivial Cycles*. The Chinese title is *A11诱导的考拉兹动力学：非平凡周期的结构约束与部分排除*.

- [English PDF](main_en.pdf) and [LaTeX source](main_en.tex)
- [Chinese PDF](main_zh.pdf) and [LaTeX source](main_zh.tex)
- [Shared bibliography](references.bib)

The papers include complete A11 returns, exact cycle algebra and rational closure, sharp integer height, successor compensation, Laurent–Farey certificates, joint bridge bounds and explicit low-valuation normalized-gap relaxations, inherited A3 exclusion, saturation and growth valuations, one-exception and concentrated multi-exception families, and the limitations of finite prefixes and fixed closure moduli. They do not claim a proof of the Collatz conjecture or an arXiv submission.

## Mathematical and computational scope

Here `p` counts complete A11 returns, including the entire intervening A01 bridge. It is not the ordinary odd-step count or the literature's local-minimum count. The certified all-valuation, all-positive-gap exclusions are `p≤26` from the completed local `2^32` verification and `p≤81` when using Bařina's published `2^71` verification. The successor compensation strengthens the height envelope but does not certify the next values `27` or `82`.

The three one-exception block families are excluded for every `p≥2`, `t≥1` with positive gap, without any convergence-height input. The concentrated multi-exception theorem extends this to all longer ascents lying in a cyclic span of at most `floor(3p/4)`, including every arrangement with at most two positive increases. Its proof combines exact residual divisibility, 24,568 finite monotonicity endpoints and an analytic Laurent tail for `p≥8192`. These are theorems about three specified templates. Arbitrary dispersed arrangements, mixed bridges and the general small-gap problem remain open.

The pinned upstream source is [commit 8171a4c8460ecf70727de6875ec72a224e09d029](https://github.com/selectist377/A11-Induced-Collatz-Dynamics/tree/8171a4c8460ecf70727de6875ec72a224e09d029). Conditional A31 structural assumptions and A01Cap30 are not imported as proved facts.

## Building the papers

Run the following from this `paper` directory with a working TeX distribution. The English paper uses `article` and is compatible with pdfLaTeX; the Chinese paper uses `ctexart` with `fontset=fandol` and requires XeLaTeX or a compatible Unicode engine. Both use BibTeX and standard AMS, table, URL, and hyperlink packages. Fandol Chinese fonts and the `ctex` package must be installed.

```sh
pdflatex -interaction=nonstopmode -halt-on-error main_en.tex
bibtex main_en
pdflatex -interaction=nonstopmode -halt-on-error main_en.tex
pdflatex -interaction=nonstopmode -halt-on-error main_en.tex
xelatex -interaction=nonstopmode -halt-on-error main_zh.tex
bibtex main_zh
xelatex -interaction=nonstopmode -halt-on-error main_zh.tex
xelatex -interaction=nonstopmode -halt-on-error main_zh.tex
```

With `latexmk`, the equivalent commands are:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main_en.tex
latexmk -xelatex -interaction=nonstopmode -halt-on-error main_zh.tex
```

The delivered PDFs were actually compiled with Tectonic 0.17.0 on 2026-12-07: English 26 pages and Chinese 23 pages, both with exit code zero. The [build record](../verification/pdf_build.json) binds the unchanged pre/post LaTeX and bibliography hashes to the generated PDFs; the [English](../verification/pdf_en_build.log) and [Chinese](../verification/pdf_zh_build.log) compiler logs are included. The commands above are alternative build instructions. Poppler 26.11.0 successfully extracted text and font metadata and rendered sample pages. The [visual-review record](../verification/pdf_visual_review.md) identifies the pages actually opened. Source checking and sample-page inspection do not replace mathematical review. The [Lean record](../verification/lean_build.json) separately records actual direct Lean 4.19.0 compilation of the limited algebraic formalization.

## Immutable extension-four evidence

The archived fourth extension remains separate from the newer results:

- [Original v2 archive](../artifacts/A11_extension4_bundle_v2.zip)
- [v2 package record](../artifacts/EXTENSION4_PACKAGE_RECORD_v2.json)
- [v2 validation record](../artifacts/EXTENSION4_PACKAGE_VALIDATION_v2.json)
- [Hash-verifying extractor](../tools/unpack_evidence.py)

Its SHA-256 is:

```text
bc4afcf7d4bdb35ac6db8f57f421c149b963c529526b5c4a178169283ddec8ec
```

The archive has 16,057 members, 72,476,451 compressed bytes, and 509,570,300 uncompressed bytes. From the repository root, extract to a new destination:

```sh
python3 tools/unpack_evidence.py --destination .work/paper-evidence
```

The research root is then `.work/paper-evidence/a11-cycle-study-20261205`. The extractor validates the archive hash, member paths, duplicate members, symlinks, total count and size; it refuses to overwrite an existing destination. The archive entry-point document is `EXTENSION4_README.md` within that extracted root.

From that research root, examples of fresh-output reproductions are:

```sh
python3 -B extension4/audit_height_completion.py --small-only --output paper_small_audit_fresh.json
python3 -B extension4/audit_height_completion.py --generator extension4/residue_descent32_results.json --independent extension4/residue_descent32_independent.json --output paper_completion_audit_fresh.json
python3 -B extension4/sharp_laurent_records.py --height-input extension4/residue_descent32_results.json --output paper_sharp_fresh.json
python3 -B extension4/audit_sharp_laurent.py --input paper_sharp_fresh.json --height-input extension4/residue_descent32_results.json --output paper_sharp_audit_fresh.json
python3 -B extension4/joint_bridge_bound.py --output paper_joint_bridge_fresh.json
```

Choose new output names if these names already exist. Keep Python assertions enabled; do not use `-O`.

The local-height audit compares two saved completed `2^32` runs and performs explicitly limited small cases; it is not a third full run. Each completed run covered 1,073,741,824 A11 starts and executed 1,859,755,320 ordinary odd steps. The A3 audit validates saved source bindings, counts, coverage information, suffix inequalities, and endpoint replays; it does not independently regenerate the entire large tree. The quick commands do not rerun either full local-height enumeration, the complete A3 computation, or Bařina's external `2^71` verification.

## Extension-five addendum and current v2 certificates

The reviewed additions and detailed commands are in [the extension-five README](../research/extension5/README.md). The byte-preserved original source archive is [the extension-five addendum](../artifacts/A11_extension5_addendum.zip); original and delivered-file hashes are recorded in [its package record](../artifacts/EXTENSION5_PACKAGE_RECORD.json). The addendum archive SHA-256 is:

```text
f178a38fa8dc1f4f0d643b3236378808b7955e22789dcca88af2fe45c734a92d
```

Use the current [v2 certificate](../research/extension5/adaptive_results_v2.json) and [v2 independent audit](../research/extension5/adaptive_audit_v2.json). The unversioned historical outputs remain provenance records; their source digests must not be mixed with the current programs.

From the repository root:

```sh
python3 research/extension5/adaptive_one_defect.py --output research/extension5/adaptive_results_paper_fresh.json
python3 research/extension5/adaptive_independent_check.py --certificate research/extension5/adaptive_results_paper_fresh.json --output research/extension5/adaptive_audit_paper_fresh.json
python3 research/extension5/descent_checks.py --limit 1000000 --families 32 --output research/extension5/descent_paper_fresh.json
python3 research/extension5/descent_review_adaptive.py --certificate research/extension5/adaptive_results_v2.json --output research/extension5/descent_review_adaptive_paper_fresh.json
python3 research/extension5/review_height_shift.py --certificate .work/paper-evidence/a11-cycle-study-20261205/extension4/sharp_laurent_records32_results.json --output research/extension5/review_height_shift_paper_fresh.json
```

These standard-library programs support Python 3.9 or later and preserve existing outputs. The final command depends on the earlier extraction. The independent successor checker has a fixed output filename; use the isolated-copy instructions in the extension-five README to preserve its saved result. Repository Markdown has adjusted source links, whereas its Python and JSON copies retain the archived bytes; archived proof-file hashes refer to the original addendum text.

The one-exception independent audit reconstructs all 6,136 endpoints, checks the sole exact remainder exception, and replays 18 rational words through 33,887 ordinary odd steps. The successor check covers 250,000 A11 starts below one million: 249,484 defined returns and 516 starts that reach one, plus 64 selected equality-family checks. These are finite implementation checks; the manuscripts' analytic arguments establish their stated infinite ranges.

## Sixth-extension evidence

The [sixth-extension guide](../research/extension6/README.md) provides the rational normalized-gap relaxations and concentrated multi-defect theorem, their original archive, source-bound independent reviews and exact checks. The [publication reproduction](../verification/publication_extension6.json) actually regenerated both multi-defect certificates and compared their full stable contents and endpoint streams. It also regenerated the rho result in normal and optimized modes. All four commands passed.

From the repository root, choose fresh paths:

```sh
python3 -B tools/reproduce_extension6.py --report .work/fresh_extension6_report.json
```

The helper stages the unchanged original checkers with their required frozen input, preserving source bindings. No historical full-height computation is repeated. The analytic proof, not finite examples alone, supplies the infinite tail.

## 中文说明

两篇论文的核心定义、定理、证明及计算可信边界一致。`p` 表示包含完整 A01 桥的 A11 返回数；不应与普通奇数步数或文献局部极小点数混用。正式全赋值、全正间隙结果为本地验证支持的 `p≤26`，及采用 Bařina 已发表高度后支持的 `p≤81`。一位记忆的改进仍未使下一档通过。第六扩展排除三种固定桥模板中较长上升集中于至多四分之三圈长区段的全部字，尤其覆盖任意位置的至多两个异常块；一般分散与混合桥情形仍未解决。

英文 26 页、中文 23 页 PDF 均已于 2026-12-07 实际编译成功，并保存源码绑定的构建记录。第四续篇 v2 原包不可变，第五、第六续篇分别交付。快速复现读取既有大型完成记录并进行指定的精确检查，不等于重跑十亿规模计算。Lean 已实际编译的范围限于所列仿射代数和选定算术，不覆盖完整论文。源文件检查、实际排版编译、独立算术审核及数学证明的覆盖范围分别记录。
