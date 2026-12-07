# 归一化间隙新增段落定点审阅 / Scoped normalized-gap review

审阅日期：2026-12-07。结论：**下列三个指定新增段落的数学内容通过定点审阅**。原独立说明复制至出版目录时的两处链接及复现路径问题，已在 parent 另行授权的三份发布适配副本中解决，见末尾执行记录。本次未修改数学源码或原始三份审计文件；写入范围仅为本报告与三份发布副本。parent 已授权出版源码的本轮修改，因此当前哈希不同于早先冻结快照属于预期来源变化。

**范围与绑定。** 本次只审阅下列内容，并读取紧邻的 `cor:jointheight` 作为前提。未审阅其他章节、本轮多异常定理、整篇证明、PDF 构建或大规模高度计算。整文件哈希仅记录审阅采样时状态；后续其他章节变动不影响已绑定段落本身。段落 SHA-256 是主要审阅标识。

| 文件 | 仅本次审阅范围 | 段落 SHA-256 |
|---|---|---|
| [英文论文](../../paper/main_en.tex#L523) | `Explicit normalized-gap exclusions and their relaxations`；采样时 523–571 行 | `d658043dd1f02a412cc9d8645a05d32669a5860e1d977937acd76e6cc763485c` |
| [中文论文](../../paper/main_zh.tex#L458) | `低赋值的显式归一化间隙排除与放缩`；采样时 458–505 行 | `def6e37f1e8d46b4c43ec4930bf49503cfae289bec122733fecae56624ecebe3` |
| [README](../../README.md#L29) | `Explicit gap exclusions for the low-valuation layers`；采样时 29–54 行 | `51689214f46529cf89da88c108b8cf5f82f9c387527279caea3964b95fec7112` |

段落哈希提取规则：从该标题的第一个字节开始，直到下一个同级标题的第一个字节之前；包含段内及标题间的原始空行，不作空白、换行或 Unicode 归一化。TeX 的下一个同级标记为 `\subsection{`，README 为下一个 `## `。这允许其他章节插入后按标题重新定位。

采样时整文件 SHA-256（与上表顺序对应）：

```text
paper/main_en.tex  e4851f38b45f224387fc1173fc7b18a41cc34b5e60138ed447be6d77d98e775d
paper/main_zh.tex  48f1f10057a20bf7a70f2ef9545a85cd3f9e0a9619da2c1873f3dcfe1f93313a
README.md         3160699dd7ab8ca5e5918e980dd5ae9aabb3918c6d4de22a5c27f63b6422115b
```

**数学核对。** 当前英中正文与 README 都明确限制 `a∈{0,1,2}`，并要求 `a*≥a`、`Z≥N≥4`。早先版本未显式写出这一限制，而前一推论允许 `a=3`；parent 已补全，避免尺度常数集合被误读为覆盖第四行。该问题已解决。

记 `R=−ln(1−b/N)/t`、`U=b(2N−b)/[2tN(N−b)]`、`V=b/[t(N−b)]`。三个文本正确保留了

\[
 \rho\le R<U<V.
\]

对 `0<x<1`，正项级数给出

\[
 x+x^2/2< -\ln(1-x)<x+x^2/[2(1-x)]<x/(1-x).
\]

第一个严格号来自 `k≥3` 的正尾项；第二个来自将 `k≥2` 的系数 `1/k` 上界替换为 `1/2`，其中 `k=3` 严格；最后两个有理式相差 `x²/[2(1−x)]>0`。因此这是无穷级数证明，不是数值拟合。对本次三行，`x=b/N` 均在 `(0,1)` 内。

三行 `U` 展开分别为

\[
 \frac{4N-1}{4N(2N-1)},\qquad
 \frac{3(8N-3)}{16N(4N-3)},\qquad
 \frac{63(128N-63)}{640N(64N-63)};
\]

三行 `V` 为 `1/(2N−1)`、`3/(8N−6)`、`63/(320N−315)`。恒等式 `U=V(1−b/(2N))` 正确。已用独立的 Python 标准库 `Fraction` 精确核对三个一般式在 `N=2^32,2^71` 的实例、上述乘因子，以及正文中的六个 `V` 精确分数：

| 高度 | 三行 `V`，已精确核对 |
|---|---|
| `2^32` | `1/8589934591`；`3/34359738362`；`63/1374389534405` |
| `2^71` | `1/4722366482869645213695`；`3/18889465931478580854778`；`63/755578637259143234191045` |

由于 `R<U` 严格，`ρ≥U` 包含有理阈值上的等号并排除所有返回数，逻辑成立。文本没有把它误写成周期存在的充要判据。仅凭保留的 `ρ≤R`，直接排除的是 `ρ>R`；**本次出版段落没有主张 `ρ=R` 被排除，也没有主张该等号存在整数周期。** 这与[独立说明](rho_scaling_note.md)通过额外等号分类获得更强结论没有矛盾；该额外分类不是本次出版段落的证明依赖。

`H(ρ)=b/(1−exp(−tρ))`、`Z≤H<b+b/(tρ)`，以及两个极限 `lim_(ρ→0+)ρH=lim_(N→∞)NR=b/t` 均正确。三项常数 `1/2,3/8,63/320` 与当前 `a∈{0,1,2}` 一致。表述明确属于包络尺度，没有推出实际整数周期的 `Z~b/(tρ)`，也没有宣称存在达到该尺度的整数周期。

高度证据及开放范围表述准确：本地 `2^32` 使用已有完成的下降验证，`2^71` 另依赖已发表外部验证。本次新增排除不限制 `p`；固定验证高度下仍保留靠近零的正间隙区间。README 没有把既有 `p≤26/81` 的结论外推到所有无界返回数。英中正文、README 的结论强度一致。

**原说明复制后的链接检查。** 已检查[原说明](rho_scaling_note.md)全部四个 Markdown 链接。其当前 SHA-256 为 `704d5d647453dd26c7180b2ad90112b1bd4ea44896664b4eba9bfff0e740f8df`；本次没有修改原件。原目录为 `a11-cycle-study-20261205/extension6`，计划目标为 `A11-Induced-Collatz-Cycle-Analysis/research/extension6`。

| 原说明中的目标表达式 | 原样复制后的结果 | 仅发布副本建议改为 |
|---|---|---|
| `../../paper/main_en.tex#L454` | 错误增加第二层仓库名，指向不存在的 `A11-Induced-Collatz-Cycle-Analysis/A11-Induced-Collatz-Cycle-Analysis/paper/main_en.tex` | `../../paper/main_en.tex`；若保留行锚点，发布时重查对应行号。原 `#L454` 是 joint-envelope 背景，不是新增小节起点。 |
| `../../README.md#L29` | 同样错误增加第二层仓库名 | `../../README.md#explicit-gap-exclusions-for-the-low-valuation-layers`，或在发布时复核 `#L29`。 |
| `rho_scaling_check.py` | 同目录链接可移植；前提是同时复制该文件 | 无需改写。 |
| `rho_scaling_check.json` | 同目录链接可移植；前提是同时复制该文件 | 无需改写。 |

这两处源文件链接有意离开 `research`，目标仍在出版仓库内；问题是多余的仓库名，而非需要改成网络绝对地址。检查时发布目标中的三个配套文件尚不存在，因此同目录链接属于复制完成后的条件性有效。

**与链接相关的复现注意项（不更改原证据）。**

* [原说明](rho_scaling_note.md)的复现命令以旧 workspace 为根，使用 `a11-cycle-study-20261205/extension6/...`。发布副本若要求从出版仓库根运行，应写成 `python3 research/extension6/rho_scaling_check.py` 及 `--check` 版本。
* [原核验器](rho_scaling_check.py#L19)使用 `ROOT=HERE.parent.parent`，输入键再加 `A11-Induced-Collatz-Cycle-Analysis/` 前缀。移到出版仓库 `research/extension6` 后，`ROOT` 已是仓库根，继续加前缀会形成上述双重仓库路径。发布适配副本需要调整输入路径，而原历史核验器保持不变。
* 原核验器还绑定修改前的英文论文及 README 哈希。parent 本次授权修改后，这些旧哈希与当前源码不同是预期的；不能声称旧 `--check` 能对当前源码重新通过，也不能将来源变化误记为数学反例。应保留历史输入和证书绑定，或明确另建适配当前来源的发布版本并重新生成其证书、哈希。仅改说明链接而继续把旧证书当作当前源码证明，会混淆证据版本。
* 原说明开头的“publication is unchanged / 未修改出版文件”描述原独立审计当时的操作范围。复制时应给历史版本说明，以免读者把它解读为 parent 后续也从未修改出版源码。

English verdict: the three hash-bound additions correctly state the conservative chain `ρ≤R<U<V`, include equality only at the rational exclusion thresholds, and preserve the height assumptions and small-gap limitation. No logarithmic-endpoint exclusion is claimed. The stronger separate note is compatible. The separately authorized publication copies below implement the source-link and reproduction-path adaptations while leaving the historical artifacts unchanged.

**发布适配执行记录（parent 追加授权后完成）。** 已创建[发布说明](../../research/extension6/rho_scaling_note.md)、[发布核验器](../../research/extension6/rho_scaling_check.py)、[发布证书](../../research/extension6/rho_scaling_check.json)。没有改动其他出版文件。

发布说明的四个相对链接现均解析到出版仓库内部的实际文件；正文来源链接改为 `../../paper/main_en.tex` 和 `../../README.md#explicit-gap-exclusions-for-the-low-valuation-layers`，同目录程序与证书链接保留。命令以出版仓库根为基准；说明新增适配背景、历史源码哈希和原始三份文件哈希，明确其额外等号分类未成为出版小节的主张。

发布核验器的 `INPUT_HASHES` 只绑定发布说明；输出 JSON 记录当前说明与程序哈希，旧源码哈希仅置于 `historical_source_sha256` 来源元数据。数学代码与数值结果未改：除 `build_report` 的来源绑定及元数据外，所有函数的 AST 与原版相同，参数表 `ROWS` 亦相同；原 JSON 中全部数学字段与发布 JSON 逐项相等。原始三份文件 SHA-256 再核对无变化。三个出版审阅段落的哈希再次复核亦与上表相同。

在出版仓库根实际执行并通过：

```sh
python3 research/extension6/rho_scaling_check.py
python3 research/extension6/rho_scaling_check.py --check
python3 -O research/extension6/rho_scaling_check.py --check
```

发布产物 SHA-256：

```text
rho_scaling_note.md     d3e609be97ba140aaf60399c5a99de03bee17096c1aee272df2ceab76cdc0f51
rho_scaling_check.py    2366c02fd41ce9ba7cc3ac58ab1f663e38a390bfd124284a46948c2f8d22cabe
rho_scaling_check.json  e809c17be937e17d19710de6e978a1a0431c3e752b52ab0b11e4d624ac18cf1e
JSON canonical payload 77a0908c176008953d08b19fde9491ba330bb74dc67b8d1d642e979ccd578678
```

哈希依赖无循环：说明保留历史信息但不含其自身或当前程序哈希；程序固定说明哈希；JSON 记录说明与程序哈希；JSON 的载荷哈希排除自身字段。
