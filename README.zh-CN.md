# $n^2+1$ 最大素因子 1.323 指数界的 Lean 4 形式化

[English](README.md) · **简体中文**

本仓库收录一份无条件的 Lean 4 证明。对无穷多个自然数 $n$，$n^2+1$ 的最大素因子严格大于 $n^{1.323}$。哥德巴赫研究台于北京时间 2026 年 12 月 6 日验收该证明，任务编号为 `L-quadratic-primes-lpf-baseline`。本仓库的五个 Lean 源文件与权威验收版逐字节一致。 [官方验收与发布记录](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a487d21a933eb12d4a4e1e4593062d1a8a1c080c)

## 形式命题

```lean
theorem Conjectures.QuadraticPrimes.LpfBaseline :
    ∀ B : ℕ, ∃ n p : ℕ, B < n ∧ Nat.Prime p ∧ p ∣ n ^ 2 + 1 ∧ n ^ 1323 < p ^ 1000
```

对任意给定上界 $B$，定理都给出一个更大的 $n$ 和满足条件的素数 $p$。自然数幂不等式精确表达了严格阈值 $p>n^{1323/1000}$。最终定理的公理依赖为 `propext`、`Classical.choice` 和 `Quot.sound`。 [Lean 入口模块](lean/Conjectures/QuadraticPrimes/LpfBaseline.lean)

## 证明结构

证明首先通过受限冯·芒戈尔特除数和归约，把最大素因子下界转化为平滑二次根计数的估计。解析模块形式化 Type I 和 Type II 估计，并将其应用于筛权。Buchstab 部分用 256 格固定点证书，在 Lean 中核验精确整数总和 `152523463059783`。入口模块把解析估计和数值证书合起来，构造冻结命题所需的自然数见证。 [除数和归约](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a490a53aa5b8a960caf99ad4aad5d91844e4e567)

| 模块 | 内容 |
| --- | --- |
| [`LpfSieveCore`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfSieveCore.lean) | 二次根计数、Perron 分离、筛法恒等式及数值证书定义 |
| [`LpfAutomorphicKernel`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfAutomorphicKernel.lean) | 自守核和统一谱估计 |
| [`LpfAnalyticRemainder`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfAnalyticRemainder.lean) | 解析转移和第一部分格点证书 |
| [`LpfNumericalCertificate`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfNumericalCertificate.lean) | 中间部分格点的精确值 |
| [`LpfBaseline`](lean/Conjectures/QuadraticPrimes/LpfBaseline.lean) | 最后一部分格点、精确总和及冻结定理 |

## 复现核验

需要 Python 3 和 Lean 工具链管理器 `elan`。复验固定 Lean `4.36.0` 和 Mathlib 提交 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。脚本检查五个证明文件和十一份社区依赖源码的 SHA-256，准备固定版本的 Mathlib 缓存，按依赖顺序逐个编译，并核查最终定理的公理报告。每次只有一个 Lean 进程，使用两个工作线程。首次运行会下载 Lean 依赖和编译缓存。 [安装 elan](https://github.com/leanprover/elan) · [复验版本锁](replay-lock.json)

```bash
git clone https://github.com/LiYian2/quadratic-prime-factor-1323-lean.git
cd quadratic-prime-factor-1323-lean
python3 scripts/replay.py
```

只核对固定源码时运行 `python3 scripts/replay.py --sources-only`。已有匹配的 Goldbach 检出和 Mathlib 缓存时，可运行 `python3 scripts/replay.py --upstream /path/to/goldbach-proofs --skip-cache`。复验产物默认放在 `.replay/`。 [复验脚本](scripts/replay.py) · [证明文件校验和](SHA256SUMS)

## 参考文献与署名

- Jori Merikoski，*On the largest prime factor of $n^2+1$*。 [arXiv:1908.08816v3](https://arxiv.org/abs/1908.08816v3)
- Lasse Grimmelt 与 Jori Merikoski，*On the greatest prime factor and uniform equidistribution of quadratic polynomials*。 [arXiv:2505.00493v2](https://arxiv.org/abs/2505.00493v2)
- Lasse Grimmelt 与 Jori Merikoski，*Weighted averages of $\operatorname{SL}_2(\mathbb R)$ automorphic kernel, Part I: non-oscillatory functions*。 [arXiv:2505.00489v2](https://arxiv.org/abs/2505.00489v2)
- JinWen Li，*A recursive Buchstab switching improvement for the greatest prime factor of $n^2+1$*。 [固定版手稿](https://github.com/CGandGameEngineLearner/landau-fourth-problem-1.323/blob/42cd8945093d9c82379dc9193b2e5fb6c8758c78/paper/landau_lpf_1_323.tex)

本形式化由 GitHub 账号 `LiYian2` 提交，使用了 AI 辅助。数值复验依据所引手稿中的界在 Lean 中独立实现，上游 GPL-2.0-only 证书软件作为数值方法参考。本仓库的形式化快照和复验脚本按 Apache-2.0 许可发布。 [原始证明与署名](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a487d21a933eb12d4a4e1e4593062d1a8a1c080c) · [上游证书](https://github.com/CGandGameEngineLearner/landau-fourth-problem-1.323/tree/42cd8945093d9c82379dc9193b2e5fb6c8758c78) · [许可](LICENSE)

如需引用本软件制品，请使用仓库的引用元数据。 [CITATION.cff](CITATION.cff)
