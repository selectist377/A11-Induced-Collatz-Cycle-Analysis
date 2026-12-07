# 第五续篇：整数记忆势与一异常块族排除

本目录交付两个新结果及双向独立审核。它们都没有证明所有正整数 Collatz 周期不存在，也没有提高此前认证的完整 A11 返回数界 `p≤26`（本地高度输入）或 `p≤81`（采用已发表高度输入）。这里 `p` 为完整返回数，`Q` 为普通奇数步数，二者不同。

## 两个结果与适用范围

**整数记忆势。** [完整证明](descent_potential.md)对真实正整数完整 A11 返回给出非特殊边的锐界

\[
F(z)=\frac9{32}z^{\log_2 3}+\frac{37}{32}.
\]

特殊边对应 `z=2^(ell+1),ell≡4 mod8`；其后继边界的三进赋值为零，且非 2、3 奇数部分至少为 23。因此特殊边不能相邻，后继边有额外补偿。将这一位记忆纳入整数修正高度 `Y=(3/4)^e z`，得到全圈可求和的势递推与更强的高度必要条件。统一平移常数在高度足够大时可取 `391/125`。这是整数必要条件；原高度和修正高度均不保证逐步下降。所有边界三进赋值，包括 0、1、2，均在适用域内，且不假设正间隙有固定下界。

**一异常上升块三族完整排除。** [完整证明](adaptive_proof_note.md)对字 `X^(p−1)Y_t`，其中 `Y_t` 只将 `X` 的上升长度增加 `t≥1`，排除下列三族的全部正整数闭合：

| 边界三进赋值 | 基础上升长度 ell | 固定桥 w | 参数范围 |
|---:|---:|---|---|
| 0 | 1 | (2,2) | 所有 p≥2、t≥1、Delta>0 |
| 1 | 2 | (3) | 同上 |
| 2 | 6 | (2,5) | 同上 |

异常块消元给出整数闭合必要式 `Delta|JA(3^t−2^t)`。6,136 个单调端点覆盖有限前段的 2,901,324 组参数，Laurent 双对数下界严格覆盖全部 `p≥2048` 的无穷尾。该定理不依赖 Collatz 已验证起始高度，但依赖明示的 Laurent 文献定理与精确有限算术。它不涵盖多异常块、不同桥混用或其他基础长度。其有理闭合字可以有任意小正间隙，这不等于整数周期存在。

[势函数的独立审核](adaptive_review_descent.md)和[异常块排除的独立审核](descent_review_adaptive.md)均未发现实质数学缺口。Smith 形、素数幂反例与重复字消元另见异常块证明；它们限定了固定精度筛选的逻辑能力，没有否定对本原字的自适应方法。

## 证据与版本

| 文件 | 证据层级与实际范围 |
|---|---|
| [整数返回检查结果](descent_checks_results.json) | 全部 `3≤u<1000000,u≡3 mod4`：250,000 起点、249,484 完整返回、516 未定义；另查两个锐族各 32 例 |
| [势函数独立重放结果](adaptive_review_descent_results.json) | 独立重做上述范围，另查 408 个形式记忆权重实例 |
| [一异常块 v2 证书](adaptive_results_v2.json) | 6,136 个精确端点及尾界有理常数 |
| [一异常块 v2 独立审核](adaptive_audit_v2.json) | 独立重算端点；18 个有理字、33,887 普通步重放；故意损坏记录均拒绝 |
| [第三路端点检查](descent_review_adaptive_results.json) | 未导入上述两程序，独立重算全部端点并直接求解 360 个模数实例 |
| [运行模式检查](adaptive_runtime_checks.json) | v2 断言关闭保护、Python 3.9 语法与旧证书摘要拒绝 |
| [高度平移比较](review_height_shift_results.json) | 精确替换旧证书中的平移常数；旧 `p≤26/81` 保持，下一档仍失败 |

[旧生成结果](adaptive_results.json)及[旧审核结果](adaptive_audit.json)保留为历史证据。当前程序对应 **v2**；旧结果中的源码摘要与新版不同，不能将两版混用。各项有限检查不是对无穷参数的枚举，解析证明负责其明示的无穷范围。

[高度比较程序](review_height_shift.py)使用显式异常检查，不依赖 `assert`；其余五个 Python 检查程序在 `python -O` 下主动拒绝。打包时的实际运行模式结果、正常执行证据来源和文件哈希统一列于[交付清单](../../artifacts/EXTENSION5_PACKAGE_RECORD.json)。高度比较在 `-O` 下的额外复核见[优化模式结果](review_height_shift_optimized_results.json)。

## 原文与来源链接

[第五续篇原文 ZIP](../../artifacts/A11_extension5_addendum.zip)逐字保存源目录定稿文件，成员前缀为 `a11-cycle-study-20261205/extension5/`，内部清单不递归包含自身或 ZIP。当前目录中的 Markdown 只增加交付说明，并把指向旧 `extension3`、`extension4`、`source/paper` 的来源链接改为[第四续篇不可变 ZIP](../../artifacts/A11_extension4_bundle_v2.zip)。原始相对路径保留在原文 ZIP 内，旧材料按原路径位于第四续篇 ZIP。

Python 和 JSON 副本保持原字节。独立审核记录的证明文件哈希属于**原文 ZIP 中的文件**；当前 Markdown 副本因顶部说明与链接迁移而具有另一哈希，两种哈希均在交付清单中记录。

## 复现

只需 Python 3.9 及以上和标准库。以下命令从仓库根目录执行；输出均选择尚不存在的新名称。已有结果不会被覆盖。

```sh
python research/extension5/adaptive_one_defect.py --output research/extension5/adaptive_results_reproduced.json
python research/extension5/adaptive_independent_check.py --certificate research/extension5/adaptive_results_reproduced.json --output research/extension5/adaptive_audit_reproduced.json
python research/extension5/descent_checks.py --limit 1000000 --families 32 --output research/extension5/descent_reproduced.json
python research/extension5/descent_review_adaptive.py --certificate research/extension5/adaptive_results_v2.json --output research/extension5/descent_review_adaptive_reproduced.json
```

高度平移比较读取上一续篇的已存证书。先将已固定的旧包安全解压到一个新目录；该步骤验证 ZIP 哈希，不重新运行旧的十亿规模核验。

```sh
python tools/unpack_evidence.py --destination .work/extension5-height-repro
python research/extension5/review_height_shift.py --certificate .work/extension5-height-repro/a11-cycle-study-20261205/extension4/sharp_laurent_records32_results.json --output research/extension5/review_height_shift_reproduced.json
```

[势函数独立检查器](adaptive_review_descent_check.py)的输出名固定。为原样复现并保留已存结果，在一个新目录复制其四个输入文件再运行：

```sh
python - <<'PY'
from pathlib import Path
import shutil
root = Path('research/extension5')
dest = Path('.work/extension5-descent-review-repro')
dest.mkdir(parents=True, exist_ok=False)
for name in ('adaptive_review_descent_check.py', 'descent_potential.md',
             'descent_checks.py', 'descent_checks_results.json'):
    shutil.copyfile(root / name, dest / name)
PY
python .work/extension5-descent-review-repro/adaptive_review_descent_check.py
```

最后一条命令会记录当前交付副本的证明哈希；若需要与已存审核的原文哈希逐字对应，应从第五续篇原文 ZIP 取同名证明文件。检查器对源代码和有限证据的摘要仍保持严格绑定。

没有在本目录重新执行旧的大规模高度核验，也没有把任何新结果表述为全部周期排除或 Lean 内核验证。一般合法字的无界异常结构及最终整数闭合障碍仍未解决。
