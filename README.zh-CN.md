[English](README.md) | 简体中文

# GROVE

[项目网页（中文）](https://grove-aaai2027.kajiyuki02.chatgpt.site/?lang=zh) · [Project website](https://grove-aaai2027.kajiyuki02.chatgpt.site/)

**GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?** 的代码、处理后数据与评测工具。论文已被 **AAAI 2027 接收**。

蛋白质序列与功能描述的匹配分数很高，可能源于对目标功能的响应，也可能源于与已知参考蛋白相似，或对许多描述都具有较高匹配度。**GROVE 将这些解释分开评估。** 给定候选序列、指定功能、共享评分模型和声明的参考数据库，GROVE 分别报告参考控制与同任务目标排序，并保留结构和注释作为辅助证据。

[![GROVE 的参考控制、同任务目标排序与辅助诊断流程](docs/assets/workflow.svg)](docs/assets/workflow.svg)

[查看完整大图](docs/assets/workflow.svg) · [PDF](paper/figures/figure1_workflow_static.pdf) · [PNG](docs/assets/workflow.png)

仓库提供与论文对应的处理后数据、评分入口、分析脚本和图形生成代码。已发布的排序表包含三个评测范围内的 **3,061 条候选记录**。主要结果可基于保留分数在 CPU 上复核；重新运行模型评分需要另行配置外部资源。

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

# 校验发布文件，并运行完整 CPU 复核。
python verify_package.py
```

第一条命令打印结果表，并保存到 `results/keyword_results.json`。脚本按候选 ID 联结序列有效性、目标与控制文本的分数差、参考序列一致性和目标排序；缺失分数、重复 ID 或非有限数值会触发错误。

校验器首先检查 `MANIFEST.sha256`，随后在临时副本中运行历史分析，结束后再次确认发布文件未改变。详细输出和预期结果见[复现指南](docs/REPRODUCIBILITY.md)。

## 评测数据

| 范围 | 功能规格数 | 候选记录数 | 排序池 |
|---|---:|---:|---:|
| 关键词系统比较 | 260 | 1,381 | 260 个功能规格 |
| 关键词全部输出 | 260 | 780 | 260 个功能规格 |
| 描述引导评测 | 300 | 900 | 300 个功能规格 |

匹配的 ESM3 分析使用关键词比较中的 **210 对功能规格**。260 条关键词规格包含 **195 个不同文本字符串**；原协议保留规格行，不按文本去重。比较系统时需要考虑候选数、规格子集和重复输出。

数据位于 `data/processed/`。候选 ID 是联结键，功能规格 ID 仅在所属任务内有效。原始基准缓存、模型权重和完整参考数据库需单独获取。字段、搜索含义和来源缺口见[数据说明](docs/DATA.md)。

## 复现论文结果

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

### 关键词比较

六个系统共享 260 个功能规格的排序池，但候选数和规格子集不完全相同。

| 系统 | 候选数 | 控制差值为正 | 参考门控通过率 | 完整 RC | MRR |
|---|---:|---:|---:|---:|---:|
| 精确检索 | 131 | 0.939 | 0.000 | 0.000 | 0.425 |
| CFP-Gen | 260 | 0.773 | 0.812 | 0.612 | 0.190 |
| ESM3（InterPro 条件生成） | 210 | 0.724 | 0.876 | 0.633 | 0.152 |
| ESM3（无条件） | 260 | 0.531 | 0.988 | 0.512 | 0.026 |
| ProGen2（无条件） | 260 | 0.469 | 0.958 | 0.454 | 0.024 |
| ProtGPT2（无条件） | 260 | 0.504 | 0.950 | 0.465 | 0.021 |

完整 RC 是候选**同时满足**序列有效、控制差值为正和参考门控通过三个条件的比例，不能将表中的总体比例直接相乘。

在 210 对匹配 ESM3 规格上，InterPro 条件生成使完整 RC 从 0.495 升至 0.633，MRR 从 0.021 升至 0.152；参考门控通过率则从 0.991 降至 0.876。特异性改善伴随着对已知参考蛋白更高的相似性。

## 运行评分模型

`scripts/h20/` 保留 ProTrek、ProteinCLAP、ESMFold、MMseqs2 和 HMMER/Pfam 的可选入口。目录名称沿用历史路径，不要求使用某一特定 GPU 型号。

通过 `GROVE_ASSET_ROOT` 指定外部资源目录，通过 `GROVE_OUTPUT_ROOT` 指定输出目录，再配置具体脚本的输入输出变量。排序输入清单位于 `data/processed/`。模型校验值、软件版本和配置方式见[评分说明](docs/SCORERS.md)。模型评分环境与 CPU 复核环境分开配置。

## 校验器检查什么

1. 清单中的每个发布文件与 SHA-256 校验值一致。
2. 280 项论文数值与协议检查、11 项可追溯性检查通过。
3. 散点图重建出 451 条记录及对应统计量。
4. 关键词 RC 汇总和匹配 ESM3 bootstrap 重现保留结果。
5. 8 项回归与输入验证测试通过，包括论文表格和缺失数据检查。
6. 重算 JSON 各字段一致，仅对有限浮点值允许 `1e-14` 的绝对舍入误差；计数、类型、字段和哈希严格一致。
7. 复核前后，发布输入文件保持不变。

部分检查读取保留的汇总结果，不重新运行底层模型。这些检查用于验证复现与一致性，不构成独立生物学验证。

## 已知局限

- 参考门控取决于声明的数据库与搜索设置；搜索完成但未返回命中时，记录中的零值不能证明全局新颖性。
- 目标排序按功能规格行计算，保留重复文本，并对并列分数采用最佳并列排名。
- 系统排序受阈值和参考数据库影响；匹配 ESM3 比较不是生成参数与序列长度全部严格匹配的干预实验。
- 与选择目标一致的重排指标、预测结构和注释匹配，不能证明候选具有所要求的生物学功能。
- 本版本支持保留数据上的复核，未包含重新完成全部模型评分所需的资源。

更多解释见[局限性说明](docs/LIMITATIONS.md)。

## 贡献者

[Lelecolele](https://github.com/Lelecolele) 是本仓库唯一贡献者和维护者。代码或复现问题请通过 [GitHub Issues](https://github.com/Lelecolele/GROVE/issues) 反馈。

## 许可

GROVE 原创代码采用 [MIT 许可证](LICENSE)。第三方软件、基准派生记录、论文正文和图形的权利单独说明，见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 论文

**GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?** — AAAI 2027，已接收。

仓库保留匿名[主文源码](paper/main.tex)与[补充材料源码](paper/supplement.tex)。正式论文集引用信息和 camera-ready PDF 将在可用时补充。
