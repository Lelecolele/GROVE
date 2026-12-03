[English](README.md) | 简体中文

# GROVE

[项目网页（中文）](https://grove-aaai2027.kajiyuki02.chatgpt.site/?lang=zh) · [Project website](https://grove-aaai2027.kajiyuki02.chatgpt.site/) · [当前论文证据](site/EVIDENCE.md)

**GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?** 的代码、处理后数据与评测工具。论文已被 **AAAI 2027 接收**。

**GROVE（Generator Reference-Overlap Vector Evaluation）**在功能条件蛋白质设计中区分目标特异性与参考重叠。较高的蛋白质–文本对齐分数可能来自对目标功能的响应、对已知参考的相似性，或与多种规格的兼容。GROVE 分别报告两项候选级审计，将结构与注释保留为独立的辅助诊断。

[![当前论文 Figure 1：输入、参考控制、同任务目标排序与候选诊断向量](site/assets/workflow-current.svg)](site/assets/workflow-current.svg)

[查看完整 Figure 1](site/assets/workflow-current.svg) · [论文内容摘录与来源](site/EVIDENCE.md)

本 README 依据 **2026 年 12 月 3 日论文，以及当前补充材料 L–Q 节和 R 节来源索引**更新，与项目网站一致。仓库支持已发布历史候选数据表的 CPU 重放；后续论文比较另见[证据快照](site/evidence.json)。这不表示所有扩展实验的底层材料都已公开，或都能由现有重放命令复现。

## 主要发现

- **对齐分数可能偏向精确检索。** 在 131 个共有关键词规格上，精确检索的 ProTrek 均分为 10.73，CFP-Gen 为 7.50，但所有检索参考均未通过完整参考控制。
- **远离参考不等于具有目标特异性。** 780 条 CFP-Gen 输出中有 620 条通过参考门槛，其中仅 154 条（24.8%）将目标排入 260 条文本池的前五。无条件模型的门槛通过率为 0.950–0.988，但 MRR 仍接近均匀随机排名基线。
- **条件生成在被测设置下改善平均排序，完整 RC 则依赖协议。** 两个评分器与独立生成研究支持排序增益；更强搜索或更难对照可能消除或逆转完整 RC 增益。不确定的比较也保留在下表中。

## 两项互补审计

| 审计 | 回答的问题 | 报告结果 |
|---|---|---|
| 参考控制（RC） | 候选是否优于固定对照，同时通过声明的参考门槛？ | 同一候选同时满足序列合格、目标–对照差值为正和参考门槛通过 |
| 同任务目标排序 | 指定目标在完整的同任务规格池中排在什么位置？ | MRR、Recall@5 和自身目标排名中位数 |

比较前固定评分器、对照映射、文本池、参考库与阈值。完整 RC 的分母保留所有预先指定的候选；序列不合格、差值未定义或搜索未完成均记为未通过。排序要求完整的 K 个分数，并列时取较优名次，不按 RC 通过与否筛选。完整 RC **不是各项总体通过率的乘积**。

完成搜索后未返回命中时可以通过操作性参考门槛，但 **no-hit 是独立的未解析结果，不是实测零相似度**。ProteinCLAP 跨评分器检查、语义困难对照、ESMFold pLDDT/pTM、Pfam-A/Pfam2GO 与序列重复度作为辅助证据，不作为核心审计的额外乘项。

## 实验结果

### 关键词比较

原始六系统比较采用 ProTrek、循环 +7 对照、PDFBench 参考库与 0.5 identity 阈值。各系统共享 260 条规格（195 条不同文本）的排序池，但候选数量与规格子集不同。这是诊断性比较，不能视为配对排行榜。

| 系统 | 候选数 | 控制差值为正 | 参考门控通过率 | 完整 RC | MRR |
|---|---:|---:|---:|---:|---:|
| 精确检索 | 131 | 0.939 | 0.000 | 0.000 | 0.425 |
| CFP-Gen | 260 | 0.773 | 0.812 | 0.612 | 0.190 |
| ESM3（InterPro 条件生成） | 210 | 0.724 | 0.876 | 0.633 | 0.152 |
| ESM3（无条件） | 260 | 0.531 | 0.988 | 0.512 | 0.026 |
| ProGen2（无条件） | 260 | 0.469 | 0.958 | 0.454 | 0.024 |
| ProtGPT2（无条件） | 260 | 0.504 | 0.950 | 0.465 | 0.021 |

### 原始任务配对 ESM3 比较

在原始 PDFBench 协议下，210 对历史规格的 InterPro 条件生成比较如下：

| 指标 | 无条件 | InterPro 条件 | 配对差值 [95% CI] |
|---|---:|---:|---|
| 控制差值为正 | 0.509 | 0.724 | +0.214 [0.133, 0.295] |
| 参考门槛 | 0.991 | 0.876 | −0.114 [−0.162, −0.067] |
| 完整 RC | 0.495 | 0.633 | +0.138 [0.057, 0.224] |
| 目标排序 MRR | 0.021 | 0.152 | +0.131 [0.092, 0.171] |

历史记录只确认任务配对，未确认解码设置与长度相同。上方 RC 区间与网站一致，采用当前主文表格；归档审计 JSON 与补充材料困难对照表保留的上界为 0.219。这些来源各自的估计均保留，不通过覆盖数据强行统一。详见[估计说明](site/EVIDENCE.md#what-the-comparisons-mean)。

### 跨评分器与任务的排序证据

下表为配对差值及逐项 95% 任务聚类 bootstrap 区间，每次重采样保留任务内配对和全部种子。除 ZymCTRL 比较正确与打乱的 EC 标签外，其余比较均为条件减去无条件。

| 研究 | 范围 | ProTrek ΔMRR [95% CI] | ProteinCLAP ΔMRR [95% CI] |
|---|---|---|---|
| 历史 ESM3 | 210 对任务匹配输出 | +0.1305 [0.0920, 0.1713] | +0.0930 [0.0658, 0.1225] |
| 三随机种子 ESM3 | 205 个任务 × 3 个种子；615 对 | +0.1449 [0.1141, 0.1778] | +0.0803 [0.0582, 0.1046] |
| CARE 衍生任务 ESM3 | 64 个任务 × 2 个种子；128 对 | +0.3243 [0.2388, 0.4118] | +0.1114 [0.0548, 0.1760] |
| ZymCTRL：正确与打乱 EC 条件 | 64 个任务 × 2 个种子；128 对 | +0.6274 [0.5316, 0.7206] | +0.1269 [0.0639, 0.1960] |
| 单独的 ESM3 比较 | 16 个任务 × 3 个种子；结论不确定 | +0.0576 [−0.0647, 0.2087] | −0.0306 [−0.0962, 0.0206] |

205 任务 ESM3 实验在配对内固定权重、随机状态、序列长度、温度与解码步数，并在生成前排除 5 个毒素活性任务；它与历史 210 对队列分开报告。外部研究采用固定的 137 条 EC 文本池。ZymCTRL 允许实际生成长度不同，并在查看先导结果后扩展任务，因此区间作描述性解释。不同队列与比较条件的效应大小不能构成通用模型排行榜。

**序列质量仍是局限。** 431/615 条无条件输出与 117/615 条条件输出中，单一残基占比至少为 90%。去除任一侧达到该标准的配对后剩余 115 个任务的 153 对；按任务等权的 ΔMRR 在 ProTrek / ProteinCLAP 下仍为 +0.2057 [0.1478, 0.2676] / +0.0981 [0.0590, 0.1425]。这一事后子集改变了研究群体，不能分离复杂度的因果贡献。

### 参考搜索与对照敏感性

同一批 615 对输出使用循环 +7 对照、0.5 identity 阈值。下表为条件减去无条件的完整 RC 差值，单位为**百分点**，附 95% 任务聚类区间。

| 参考库 / 搜索 | ProTrek ΔRC（百分点）[95% CI] | ProteinCLAP ΔRC（百分点）[95% CI] |
|---|---|---|
| PDFBench · 原始 | +12.20 [6.34, 18.21] | +13.66 [7.48, 20.16] |
| PDFBench · 高灵敏度 | +5.04 [−0.98, 11.22] | +5.37 [−0.65, 11.54] |
| Swiss-Prot · 原始 | +5.20 [−0.65, 11.22] | +5.37 [−0.81, 11.54] |
| Swiss-Prot · 高灵敏度 | −12.52 [−18.37, −6.50] | −12.52 [−18.54, −6.67] |

原始搜索采用灵敏度 5.7、最多 5 个命中；高灵敏度搜索采用 7.5、最多 300 个命中。PDFBench 参考库含 6,006 条序列，固定 Swiss-Prot 快照含 575,503 条，比较时阈值不变。在历史 210 对中，将循环 +7 替换为单个语义困难对照，使 ProTrek 在 PDFBench 下的 RC 增益从 +13.81 pp 变为 −0.95 pp [−9.52, 7.62]。完整文本池排序不依赖抽样对照，不随这种对照替换而改变。

来源：[当前主文证据](site/manuscript/extended_results_main.tex)、[补充材料 L–Q 协议](site/manuscript/extended_results_supplement.tex)、[三种子排序表](site/manuscript/extended_seeds_table.tex)与 [RC 敏感性表](site/manuscript/extended_seed_rc_table.tex)。

## 已发布的评测数据

| 历史范围 | 功能规格数 | 候选记录数 | 排序池 |
|---|---:|---:|---:|
| 关键词系统比较 | 260 | 1,381 | 260 个功能规格 |
| 关键词全部输出 | 260 | 780 | 260 个功能规格 |
| 描述引导评测 | 300 | 900 | 300 个功能规格 |

这 **3,061 条已发布候选记录**对应历史排序表，不是当前论文全部实验的总样本量。原始 ESM3 的 210 对分析是关键词比较的子集；260 行与 780 行 CFP-Gen 队列存在重叠。后续研究也可能复用任务，不能将各范围相加视为独立大队列。

处理后数据位于 `data/processed/`。候选 ID 标识序列，规格 ID 在任务范围内有效。原始缓存、模型权重和完整参考库需单独获取，见[数据字段与来源](docs/DATA.md)及[当前来源索引](site/manuscript/supplement_artifact_map.tex)。

## 安装

需要 **Python 3.10 或更高版本**及 `git`。CPU 复核已在本地 Windows 和 GitHub Actions 的 Linux 环境测试。以下命令无需 GPU、模型权重或 API 凭据。

```bash
git clone https://github.com/Lelecolele/GROVE.git
cd GROVE
python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

固定版本的依赖用于 CPU 复核和绘图。历史模型评分环境见[来源记录](data/processed/grove_reproducibility_provenance.json)。

## 快速开始：复算关键词比较

```bash
# 从候选级保留分数复算六系统比较。
python scripts/replay_results.py

# 校验发布文件，并运行历史数据的 CPU 复核。
python verify_package.py
```

第一条命令打印结果表，并保存到 `results/keyword_results.json`。脚本按候选 ID 联结序列有效性、目标与控制文本的分数差、参考序列一致性和目标排序；缺失分数、重复 ID 或非有限数值会触发错误。

校验器首先检查 `MANIFEST.sha256`，随后在临时副本中运行历史分析，结束后再次确认发布文件未改变。详细输出和预期结果见[复现指南](docs/REPRODUCIBILITY.md)。

## 已发布的历史分析与复现入口

| 结果 | 入口 | 对应结果 |
|---|---|---|
| 六系统关键词比较 | `scripts/replay_results.py` | 下表 |
| 五系统完整参考控制 | `src/grove_w2_leaderboard_5sys.py` | `grove_w2_leaderboard_5sys.json` |
| 匹配的 ESM3 条件生成比较 | `src/grove_esm3_conditioned_matched_audit.py` | 210 对；完整 RC 从 0.495 到 0.633 |
| 结构与匹配度散点图 | `paper/figures/build_fig3_data.py` | 451 条记录；Spearman 0.5365 |
| 补充图 | `paper/figures/gen_fig_supplement.py` | 4 张 PDF 图 |

`python verify_package.py` 在隔离副本中运行前四项分析及检查。若还要重建补充图，需要安装可用的 `pdflatex` 及 Times/newtx 字体包，然后运行：

```bash
python verify_package.py --figures
```

直接运行历史脚本可能覆盖其输出表；校验器通过临时副本保护发布数据。单独运行方式和 bootstrap 设置见[复现指南](docs/REPRODUCIBILITY.md)。

## 运行评分模型

`scripts/h20/` 保留 ProTrek、ProteinCLAP、ESMFold、MMseqs2 和 HMMER/Pfam 的可选入口。目录名称沿用历史路径，不要求使用某一特定 GPU 型号。

通过 `GROVE_ASSET_ROOT` 指定外部资源目录，通过 `GROVE_OUTPUT_ROOT` 指定输出目录，再配置具体脚本的输入输出变量。排序输入清单位于 `data/processed/`。模型校验值、软件版本和配置方式见[评分说明](docs/SCORERS.md)。模型评分环境与 CPU 复核环境分开配置。

## 校验器检查什么

1. 清单中的每个发布文件与 SHA-256 校验值一致。
2. 历史论文快照的 280 项数值与协议检查、11 项可追溯性检查通过。
3. 散点图重建出 451 条记录及对应统计量。
4. 关键词 RC 汇总和匹配 ESM3 bootstrap 重现保留结果。
5. 8 项回归与输入验证测试通过，包括论文表格和缺失数据检查。
6. 重算 JSON 各字段一致，仅对有限浮点值允许 `1e-14` 的绝对舍入误差；计数、类型、字段和哈希严格一致。
7. 复核前后，发布输入文件保持不变。

部分检查读取保留的汇总结果，不重新运行底层模型。这些检查覆盖已发布的历史分析，不覆盖当前论文的全部实验，也不构成独立生物学验证。

## 已知局限

- RC 取决于声明的参考库、搜索、阈值、序列资格与对照文本。no-hit 不能证明零相似度或全局新颖性；历史数据中的零值占位不代表实测 identity。
- 排序依赖评分器，并在包含重复文本的规格行上采用较优并列排名。无并列情况下的均匀随机基线不是重复文本池的精确零假设。
- 历史 210 对队列未确认生成参数和长度匹配；新的三种子队列匹配这些设置，但包含较多极端重复序列。这是不同研究各自的局限。
- ZymCTRL 的条件比较不同，且在先导实验后扩展；区间为描述性。单独的 16 任务 ESM3 比较仍不确定。
- 计算诊断不能证明生物学活性、从头设计来源、独立于训练数据或通用模型排序；没有新增湿实验验证生成候选。
- CPU 重放验证已保留的历史结果，不重新运行底层模型，也不表示已打包当前论文全部后续研究的复现输入。

更多说明见[局限性](docs/LIMITATIONS.md)和[当前论文来源与估计说明](site/EVIDENCE.md)。

## 贡献者

[Lelecolele](https://github.com/Lelecolele) 是本仓库唯一贡献者和维护者。代码或复现问题请通过 [GitHub Issues](https://github.com/Lelecolele/GROVE/issues) 反馈。

## 许可

GROVE 原创代码采用 [MIT 许可证](LICENSE)。第三方软件、基准派生记录、论文正文和图形的权利单独说明，见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 论文

**GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?** — AAAI 2027，已接收。

[当前论文内容摘录](site/EVIDENCE.md)记录本页和网站中的结果，不含作者及联系方式元数据。`paper/` 下的匿名[主文源码](paper/main.tex)与[补充材料源码](paper/supplement.tex)仍是较早发布快照。当前摘录用于证据查阅，不是可独立编译的完整论文包。正式出版引用与公开论文 PDF 将在可用时补充。
