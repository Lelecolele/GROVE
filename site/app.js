/* Local bilingual page copy. No visitor data is collected. */
const chinese = {
  "skip": "跳转到正文",
  "navOverview": "概览",
  "navMethod": "方法",
  "navResults": "结果",
  "navResources": "资源",
  "publicationTitle": "<span class=\"project-name\">GROVE</span>：重新思考功能条件蛋白质设计的评估——<br class=\"title-break\">目标特异性还是参考重叠？",
  "affiliationCS": "北京大学计算机学院",
  "affiliationHealth": "北京大学医学部",
  "correspondingAuthors": "* 通讯作者",
  "venue": "AAAI 2027 · 已接收",
  "paperVersion": "论文更新 · 2026 年 12 月 5 日",
  "paperSource": "结果出处",
  "supplement": "实验详情",
  "codeLink": "代码",
  "dataLink": "数据",
  "teaserCaption": "<strong>GROVE 流程。</strong>每条候选序列分别记录参考控制与目标排名。结构预测和注释匹配作为辅助证据单独报告。",
  "fullFigure": "查看完整大图",
  "abstractTitle": "为什么匹配分数还不够",
  "abstractBody": "功能条件蛋白质设计将自然语言描述或本体术语集合等功能规格转化为旨在实现该功能的蛋白质序列。基准报告蛋白质–文本对齐、可折叠性、新颖性和多样性，但指标覆盖广泛并不能解释高对齐分数的来源：它可能反映对目标的真实响应、与参考数据库中已有蛋白的相似性，或与多种规格的广泛兼容。在公开的 PDFBench 输出上，精确检索探针在两类任务的对齐指标上均超过被评估的生成模型；无条件蛋白质语言模型虽然低于参考相似度阈值，却将指定规格排在接近随机的位置。因此，排除近重复与建立目标特异性是两个不同要求。我们提出 GROVE，通过两项互补审计报告候选级诊断向量。参考控制检查候选是否优于固定对照，同时不与声明的参考高度匹配；同任务目标排序检查指定规格能否排在任务中各备选项之前。结构与注释证据作为辅助背景单独保留。在原始 PDFBench 参考设置下，InterPro 条件改善了两项审计。新增三随机种子 ESM3 生成和 64 任务酶实验，将目标排名证据扩展到两个评分器和第二个生成器 ZymCTRL。GROVE 区分单一分数混合的三种情况：精确检索、远离参考但对规格不敏感的生成，以及评分器间一致的功能条件响应。参考控制结果取决于参考库、搜索配置与对照文本；这些计算诊断不构成对生物学功能的确认。",
  "methodTitle": "评估方法",
  "methodIntro": "GROVE 为每条序列报告参考控制和同任务目标排名。参考控制包含三项检查；目标排名则比较任务列表中的全部功能。",
  "rcTitle": "参考控制（RC）",
  "rcBody": "RC 通过需要同时满足三项条件：序列长度和氨基酸字符合格，目标得分高于固定对照，已完成的参考搜索未返回超过一致率阈值的命中。",
  "rcFormula": "基本格式合格 <span>且</span> 目标得分高于对照 <span>且</span> 参考序列检查通过",
  "rankTitle": "同任务目标排名",
  "rankBody": "用同一条序列对固定任务列表中的每种功能评分。目标可能高于 RC 的固定对照，却低于其他功能。目标名次与参考重合分别报告。",
  "rankFormula": "MRR 将名次换成分数：第 1 名记 1，第 2 名记 1/2，第 10 名记 1/10，再对各序列求平均，越大越好。Recall@5 是目标进入前五的比例。",
  "methodSummary": "比较前固定评分器、对照映射、功能池、参考库和搜索设置。RC 的分母保留全部预先指定的候选；序列不合格、得分差未定义或搜索未完成，均记为未通过。历史排名分析使用完整的任务内评分向量，并列时取较前名次；不按 RC 是否通过筛选。外部实验每个实验组保留计划生成的全部 128 条输出，无效输出的名次倒数和 Recall@5 记为零。外部协议采用平均并列名次，但这些评分矩阵没有目标得分并列，因此有效输出的名次与前述规则一致。完成搜索后没有命中可以通过操作性参考门槛，但保留“未检出”状态，一致率仍未测得。",
  "resultsTitle": "主要发现",
  "resultsIntro": "在 PDFBench 输出和补充生成实验中，匹配得分、参考重合与目标排名呈现出不同的变化。以下三项发现说明了这种差异。",
  "calibrationTitle": "直接检索的匹配得分更高",
  "calibrationBody": "在 131 个共有关键词任务上，检索蛋白的平均匹配得分为 10.73，CFP-Gen 为 7.50。在 325 个描述任务上，检索得分为 13.92，ProDVa 为 8.61。两种设置中的检索序列均与声明的参考完全重合，因此全部未通过 RC。",
  "gapTitle": "通过参考门槛后，目标排名仍可能较低",
  "gapBody": "780 条 CFP-Gen 输出中，620 条通过参考门槛，其中只有 154 条（24.8%）将目标功能排进前五。对大多数通过参考检查的序列，评分模型仍把多种其他功能排在目标之前。",
  "tradeoffTitle": "功能标签改善了目标排名",
  "tradeoffBody": "主要实验中，加入功能条件后，平均目标排名得到改善。RC 增益则依赖参考库和对照文本；更灵敏的搜索或更难区分的对照会使部分增益消失或反转。",
  "metricRC": "参考控制 RC",
  "metricMRR": "功能排名 MRR",
  "metricGate": "参考序列检查",
  "chartRCLabel": "RC 通过率",
  "scale": "数值范围：0–1",
  "chartFootnote": "原始比较使用 260 条功能描述，其中有 195 条不同文本。各系统的任务子集与序列数量不同；图中 CFP-Gen 使用 260 条输出，与上方 780 条输出的分析分开。各项结果需按对应样本范围解读。评估采用 ProTrek、循环位移 +7 对照和 PDFBench 参考库，一致率阈值为 0.5。",
  "readingEyebrow": "结果解读",
  "fullResults": "查看完整结果与评估设置",
  "pairedEyebrow": "相同任务下的配对比较",
  "pairedTitle": "ESM3：有无功能标签的比较",
  "pairedIntro": "我们比较了<strong>210 对已有 ESM3 输出</strong>，每对对应相同任务，分别在有、无 InterPro 功能标签的条件下生成。这批配对样本与上方六系统图所用样本不同。",
  "pairedRC": "RC 通过比例",
  "to1": "至",
  "rcCI": "提升 +0.138，即 13.8 个百分点<br>95% 自助重采样置信区间 [0.057, 0.224]",
  "pairedMRR": "目标排名得分 MRR",
  "to2": "至",
  "mrrCI": "提升 +0.131<br>95% 自助重采样置信区间 [0.092, 0.171]",
  "pairedNote": "目标得分高于对照的比例从 0.509 升至 0.724，参考门槛通过率从 0.991 降至 0.876。这批历史配对的任务相同，但生成设置和序列长度未确认一致。评估采用 ProTrek、循环位移 +7 对照及原始 PDFBench 搜索，一致率阈值为 0.5。上方区间取自主文表格，<a href=\"EVIDENCE.md\">来源说明记录了它与历史估计的区别。</a>",
  "extendedTitle": "不同评分模型与研究中的排名变化",
  "extendedIntro": "ProTrek 和 ProteinCLAP 都在主要 ESM3 研究，以及 ZymCTRL 正确与打乱标签的比较中观察到排名增益。另一项 16 任务 ESM3 测试尚无明确结论。许多 ESM3 输出高度重复，序列质量仍需单独考察。",
  "studyColumn": "实验设置",
  "study0": "<strong>较早的 ESM3 输出</strong><small>210 对，相同任务</small>",
  "study1": "<strong>ESM3：三个随机种子</strong><small>205 个任务 × 3 个随机种子 · 615 对</small>",
  "study2": "<strong>ESM3：来自 CARE 的任务</strong><small>64 个任务 × 2 个随机种子 · 128 对</small>",
  "study3": "<strong>ZymCTRL：正确与打乱的酶功能标签</strong><small>64 个任务 × 2 个随机种子 · 128 对</small>",
  "study4": "<strong>另一项 ESM3 测试</strong><small>16 个任务 × 3 个随机种子 · 结论不确定</small>",
  "seedDesign": "205 任务的 ESM3 实验在每对输出内固定模型权重和随机状态，并匹配序列长度、采样温度与生成步数。5 个毒素活性任务在生成前排除。三个随机种子在两个评分器下的 ΔMRR 都为正，逐项 95% 区间均高于零。汇总区间按任务重采样，并保留该任务的全部三个种子。",
  "complexityNote": "<strong>排除极端重复序列后，排名增益仍然存在。</strong>无条件组的 431/615 条和条件组的 117/615 条输出中，单一氨基酸占比至少为 90%。去除任一侧达到该阈值的配对后，剩余 115 个任务的 153 对。按任务等权计算，ProTrek 的 ΔMRR 为 +0.2057 [0.1478, 0.2676]，ProteinCLAP 为 +0.0981 [0.0590, 0.1425]。这是改变了研究群体的事后子集分析，支持增益并非仅见于极端重复输出，但不能分离序列复杂度的贡献。",
  "externalNote": "CARE 衍生 ESM3 与 ZymCTRL 使用相同的 137 条不同酶功能描述构成的固定池。ZymCTRL 比较正确与打乱的 EC 标签，允许两侧实际序列长度不同。64 个任务包含扩展前已查看的 16 任务先导实验，因此汇总区间作描述性解释。ProteinCLAP 将超过 510 残基的输入截断，涉及正确标签组 32 条、打乱组 26 条输出。打乱组的一条无效输出在不变的 128 条分母中贡献零名次倒数和零 Recall@5。单独的 16 任务 ESM3 实验仍未确定增益方向。",
  "sensitivityTitle": "RC 对参考搜索设置敏感",
  "sensitivityIntro": "对同一批 615 对 ESM3 序列，提高搜索灵敏度后，PDFBench 参考库下的 RC 增益变得不确定，Swiss-Prot 下的增益则转为负值。生成序列保持不变，差异来自参考搜索。",
  "protocolColumn": "数据库与搜索设置",
  "protocol0": "PDFBench · 原始搜索",
  "protocol1": "PDFBench · 更灵敏的搜索",
  "protocol2": "Swiss-Prot · 原始搜索",
  "protocol3": "Swiss-Prot · 更灵敏的搜索",
  "searchSettings": "原始搜索的灵敏度参数为 5.7，最多返回 5 个命中；更灵敏的搜索使用 7.5，最多返回 300 个。PDFBench 含 6,006 条参考序列，所用 Swiss-Prot 版本含 575,503 条。一致率阈值始终保持为 0.5。",
  "hardControlNote": "选择哪条功能描述作对照，也会影响结果。对较早的 210 对序列，把循环位移 +7 对照换成语义更接近的功能描述后，ProTrek/PDFBench 下的 RC 增益从 +13.81 个百分点变为 −0.95 个百分点 [−9.52, 7.62]。完整功能列表的排名不使用这条单独的对照，因此排名不受这次替换影响。",
  "scopeTitle": "研究样本",
  "scopeIntro": "各研究使用不同的序列集合，部分任务存在重叠。样本量按研究分别报告。",
  "scopeRows": "原始比较中的功能描述数<br>195 条不同文本；CFP-Gen 分别分析了 260 行与 780 行输出",
  "scopeKeyword": "三随机种子 ESM3 实验的任务数<br>615 对，共 1,230 条生成序列",
  "scopeDescription": "每项外部任务实验的任务数<br>两个随机种子；固定比较 137 条酶功能描述",
  "resourceTitle": "代码与数据",
  "resourceIntro": "网站依据 2026 年 12 月 5 日更新的主文和补充材料。仓库提供处理后数据和脚本，使用已保存的评分重放公开的历史结果。部分扩展实验在此展示摘要，其完整底层输入尚未随仓库发布。复现指南列出了公开命令实际覆盖的分析。",
  "repoTitle": "GitHub 仓库",
  "repoDescription": "代码、处理后数据与复现工具",
  "guideTitle": "复现指南",
  "guideDescription": "怎样运行代码、怎样核对输出",
  "codeHeading": "重算结果表 · PYTHON 3.10+",
  "copy": "复制",
  "codeNote": "检查程序会核对文件完整性，并在临时副本中重新运行已保留的分析。",
  "boundariesEyebrow": "适用范围",
  "boundariesTitle": "计算证据的范围",
  "boundary1": "参考重合取决于声明的数据库和搜索配置；未检出时一致率未测得。原始关键词池保留重复文本，另外通过文本去重和排除可比注释检验敏感性。名次并列规则与无效输出处理遵循各实验预先规定的协议。",
  "boundary2": "匹配得分和结构预测提供计算层面的证据。生成的 ESM3 与 ZymCTRL 序列尚缺少实验验证；这些测量无法确认其生物学活性或来源，也无法排除训练数据重合。",
  "limitationsLink": "阅读局限性与数据来源说明",
  "publicationNote": "AAAI 2027 已接收。已同步 2026 年 12 月 5 日的主文与补充材料。代码和处理后数据公开于 GitHub，论文文件单独维护。",
  "maintainer": "代码仓库与网页由 <a href=\"https://github.com/Lelecolele\">Lelecolele</a> 维护。",
  "issues": "问题与反馈",
  "license": "GROVE 代码：MIT",
  "templateLicense": "网页布局：CC BY-SA 4.0",
  "templateCredit": "本页基于 <a href=\"https://github.com/eliahuhorwitz/Academic-project-page-template\">Academic Project Page Template</a> 改编；该模板源自 <a href=\"https://nerfies.github.io/\">Nerfies</a> 项目页。布局已针对 GROVE 调整。",
  "evidenceResourceTitle": "结果来源与公开范围",
  "evidenceResourceBody": "核对结果来源标识、估计口径和已公开数据范围",
  "overviewProblem": "蛋白质设计模型根据给定的功能要求生成序列。评估时，通常先看序列与目标功能描述的匹配分数。但已知蛋白也能获得高分；对同一条序列，其他功能的得分还可能更高。",
  "overviewAnswer": "GROVE 进一步检查高分来自哪里：将序列与固定参考库比对，再把目标功能放入完整的备选功能列表中排名。每条序列的结果分别反映目标偏好和参考重合。",
  "overviewLimit": "比较模型或生成设置时，这些结果能说明分数提升具体体现在哪一方面。蛋白质的实际功能仍需实验验证。",
  "exampleLabel": "示意情形",
  "exampleTitle": "高分背后的三种情形",
  "exampleBody": "假设几条序列对“分解某种糖”的匹配得分都很高，参考搜索和目标排名仍可能呈现以下三种情形。这里仅作示意。",
  "formalAbstract": "展开论文摘要",
  "protocolDetails": "计数规则与缺失结果",
  "glossaryTitle": "指标说明",
  "glossaryRC": "RC 通过率",
  "glossaryRCBody": "同时通过三项 RC 检查的序列比例。0.633 表示 63.3% 通过，每条未通过记录保留具体原因。RC 是计算判据，不是生物学实验的成功概率。",
  "glossaryMRR": "平均倒数排名（MRR）",
  "glossaryMRRBody": "对每条序列的目标名次取倒数，再求平均。第 1 名记 1，第 2 名记 1/2，第 10 名记 1/10。0.152 既不是 15.2% 的准确率，也不能换算为平均名次 1/0.152。",
  "glossaryRef": "参考门槛通过率",
  "glossaryRefBody": "这里的阈值为 0.5：本次搜索返回的命中，其比对区域内相同氨基酸的比例都不能超过 50%。完成搜索后没有命中也算通过，但仍记录为“未检出”。结论只适用于所用数据库和搜索设置。",
  "glossaryDelta": "效应大小与置信区间",
  "glossaryDeltaBody": "Δ 表示两种条件的差值，ΔMRR 为正说明平均排名得分提高。方括号是对数据重采样得到的 95% 置信区间；如果跨过零，这项分析还无法给出明确的变化方向。百分点表示比例的绝对变化：50% 到 60% 是增加 10 个百分点。",
  "pairedTakeaway": "加入 InterPro 标签后，RC 通过率从 49.5% 升至 63.3%，MRR 从 0.021 升至 0.152。Recall@5 从 0.014 升至 0.219，目标名次中位数从 140 降至 32。参考门槛通过率从 99.1% 降至 87.6%；目标–对照得分差的改善更大，因此完整 RC 仍净增加。",
  "pairedDetails": "比较设置",
  "rankingDetails": "研究结果与置信区间",
  "rankingTableGuide": "ESM3 各行计算“有功能标签减去无标签”，ZymCTRL 计算“正确标签减去打乱标签”。ΔMRR 为正，表示前一种条件的平均目标排名得分更高。括号内是逐项、按任务重采样的 95% 置信区间。各研究使用不同的任务列表，增幅大小不能用来给生成模型排名。",
  "sensitivityDetails": "参考库与搜索设置",
  "sensitivityTableGuide": "对同一批 615 对 ESM3 输出，表中计算“有功能标签的 RC 通过率减去无标签的通过率”，单位为百分点（pp）。正数表示更多序列通过，负数表示更少。括号内为按整个任务重采样得到的 95% 区间。对照采用循环位移 +7，一致率阈值为 0.5。",
  "projectPurpose": "评估生成蛋白质的目标特异性与参考序列重合。",
  "caseKnownTitle": "排名靠前，与参考序列接近",
  "caseKnownFacts": "<strong>参考搜索：</strong>检出很接近的序列<br><strong>目标功能：</strong>排名靠前",
  "caseKnownMeaning": "目标排名靠前，序列也与已知蛋白相似。仅凭相似程度还无法判断序列的来源。",
  "caseWeakTitle": "参考重合低，目标排名也低",
  "caseWeakFacts": "<strong>参考搜索：</strong>本次搜索未检出过近序列<br><strong>目标功能：</strong>排在其他功能后面",
  "caseWeakMeaning": "参考检查通过，但其他功能的排名更高。目标的绝对得分虽高，对特异性的支持仍然有限。",
  "caseSupportedTitle": "排名靠前，参考重合低",
  "caseSupportedFacts": "<strong>参考搜索：</strong>本次搜索未检出过近序列<br><strong>目标功能：</strong>排名靠前",
  "caseSupportedMeaning": "目标排名靠前，搜索也未返回过近的参考命中。这个结果依赖所用评分模型、功能列表和数据库。完整评估还包括下面的序列资格检查和固定对照比较。",
  "inputsTitle": "输入",
  "inputsBody": "每条候选序列对应一个目标功能。评估还需要固定的备选功能列表和参考数据库，并在比较前选定评分模型与搜索设置。",
  "outputsTitle": "逐条记录结果",
  "outputsBody": "记录包括序列资格、目标与对照的得分差、参考命中或未检出状态，以及目标排名。检查未通过或未完成时，同时保留原因。",
  "usefulness": "某种生成设置取得更高分数时，可以据此检查目标排名是否改善、参考重合是否变化。GROVE 评估的是生成模型已经产生的序列。",
  "modelRoles": "CFP-Gen 与三种蛋白质语言模型负责生成序列，检索基线直接选择已知蛋白。ProTrek 对序列与功能描述评分。下方三个标签展示同一批输出的 RC 通过率、目标排名和参考门槛通过率。",
  "studyTerms": "详情中的几个名称：InterPro 提供用作生成标签的蛋白质功能注释；CARE 是一项外部比较的任务来源；EC 标签表示酶功能类别；随机种子控制一次生成的随机过程，多个种子用于在不同随机抽样下重复任务。",
  "takeawayTitle": "解读设计结果",
  "takeawayBody": "GROVE 分别报告候选序列对目标功能的偏好，以及它与指定参考库的重合程度。这些结果有助于解释匹配分数的变化，并定位尚未完成或未通过的检查。",
  "navExample": "完整例子",
  "workedTitle": "计算示例",
  "workedNotice": "<strong>本例数据均为虚构。</strong>序列、功能得分和参考搜索情形用于演示计算，网页不调用模型或数据库。",
  "workedInputTitle": "1. 序列与目标功能",
  "workedCandidate": "<strong>候选序列 S001：</strong>一条 80 个氨基酸的教学序列。<strong>目标功能：</strong>“分解淀粉”。",
  "workedSequenceNote": "这 80 个字母表示一条假设序列中的氨基酸，其淀粉降解活性未经实验验证。",
  "workedSettings": "<strong>评估设置：</strong>允许 20 种标准氨基酸字符，长度范围为 40–400。用同一个模型对下方 6 种功能评分，评分前选定“转运糖类”为对照。参考库为 R-demo，搜索参数固定，一致率阈值为 50%。",
  "workedSetupNote": "R-demo 和这 6 种功能是示例设置。实际评估需记录评分模型、数据库版本和搜索参数；论文原始任务列表包含 260 条描述。",
  "workedChecksTitle": "2. 参考控制",
  "workedBasicTitle": "基本格式",
  "workedBasicText": "80 个字符均符合要求，长度也在范围内，<strong>通过</strong>序列格式检查。",
  "workedMarginTitle": "目标与固定对照比较",
  "workedMarginText": "“分解淀粉”得分为 0.72，固定对照得分为 0.48。得分差为正，<strong>通过</strong>。",
  "workedReferenceTitle": "搜索固定参考库",
  "workedSwitchLabel": "参考搜索情形",
  "workedOptionBase": "已完成 · 最高一致率 32%",
  "workedOptionClose": "已完成 · 最高一致率 82%",
  "workedOptionNoHit": "已完成 · 没有返回命中",
  "workedOptionIncomplete": "搜索尚未完成",
  "workedSwitchHint": "切换搜索情形会更新 RC；序列和 6 个功能得分保持不变。",
  "workedRankingTitle": "3. 目标排名",
  "workedRankingIntro": "让同一条序列与全部 6 条描述分别评分，再按得分排序。这些虚构的匹配分数不是概率：0.72 不表示有 72% 的功能成功率。",
  "workedFunction0": "分解蛋白质",
  "workedFunction1": "分解淀粉 · 目标",
  "workedFunction2": "分解脂肪",
  "workedFunction3": "结合 DNA",
  "workedFunction4": "转运糖类 · 固定对照",
  "workedFunction5": "结合氧气",
  "workedRankingRead": "<strong>目标在 6 种功能中排第 2。</strong>它高于固定对照，但低于“分解蛋白质”。通过 RC 与目标排名第一是两个不同的结果。",
  "workedOutputTitle": "4. 序列评估记录",
  "workedFieldCandidate": "序列 / 格式检查",
  "workedFieldMargin": "目标 − 对照",
  "workedFieldReference": "参考搜索记录",
  "workedFieldRC": "RC 结果",
  "workedFieldRank": "目标名次 / 名次倒数",
  "workedFieldRecall": "是否进入前 5",
  "workedAggregation": "<strong>批量汇总：</strong>对 RC 的 0/1 结果求平均，得到 RC 通过率；对名次倒数求平均，得到 MRR；对前 5 名的 0/1 指示值求平均，得到 Recall@5。这里的 0.50 是一条序列的名次倒数，不是整批序列的 MRR 或成功概率。",
  "workedNextStep": "后续可换用更难区分的对照，并检查结果对评分模型和参考库的敏感性。实际生物学功能需通过实验检验。",
  "workedExpand": "展开示例",
  "workedCollapse": "收起示例",
  "fullAffiliations": "完整作者单位",
  "affiliationFull": "<sup>1</sup> State Key Laboratory of Multimedia Information Processing, School of Computer Science;<br>PKU-Anker LLM Lab; Beijing Key Laboratory of Software and Hardware Cooperative Artificial Intelligence Systems;<br>Peking University, Beijing, China<br><sup>2</sup> Health Science Center, Peking University",
  "supportingProtocol": "ProteinCLAP 使用另一评分器重复得分差和排名分析，并用于 RC 敏感性检查；语义困难对照改变固定对照比较。这些稳健性分析与主要协议分别报告。ESMFold 置信度、Pfam 注释和序列重复度作为辅助字段保留。",
  "calibrationDetails": "参考校准与完整任务池排名",
  "calibrationRanking": "在全部 780 条 CFP-Gen 输出上，Recall@1 为 9.74%，Recall@5 为 28.08%，目标名次中位数为 19.5。131 个任务的注释参考蛋白达到 Recall@1 0.290、Recall@5 0.573，名次中位数为 4。在参考本身进入前五的 75 个任务上，CFP-Gen MRR 为 0.299，高于全部 131 个参考任务上的 0.249；无条件模型在两个范围中仍为 0.015–0.038。",
  "absoluteGuide": "三个新增生成实验的单元格同时给出对照组 → 条件／正确标签组 MRR。差值用未舍入得分计算，因此可能与展示均值直接相减略有差异。",
  "seedDetails": "ESM3 各随机种子的结果",
  "seedColumn": "随机种子 · 每个种子 205 对",
  "poolTitle": "改变文本池后排名增益仍然存在",
  "poolIntro": "以下比较均保留全部 210 对历史 ESM3 输出。对文本精确去重，以及进一步排除完整 GO/InterPro 标签集合可比的备选项后，排名增益仍然存在。",
  "poolDetails": "文本池规则与配对效应",
  "poolColumn": "排名文本池",
  "pool0": "原始池 · 260 条",
  "pool1": "文本精确去重 · 195 条",
  "pool2": "排除可比标签 · 166–195 条",
  "poolNote": "最后一种规则从去重池出发，在 GO 和 InterPro 两条注释轴上，排除完整标签集合存在任一方向覆盖关系的非目标备选项。保留目标代表项，配对两侧使用相同备选项。增益在同一规则内比较；减少备选项本身可能抬高绝对 MRR，因此不同规则之间的变化不代表生成质量提高。完整规则及区间见补充材料 L 节。",
  "labelResponse": "ZymCTRL 也响应实际收到的标签。将打乱组输出按其实际收到的标签评分，ProTrek / ProteinCLAP 的 MRR 为 0.6901 / 0.1774；同一批输出按原始目标评分时为 0.0462 / 0.0407。这是对相同序列的辅助比较。",
  "acknowledgments": "本研究部分受国家自然科学基金项目资助（项目编号 62276002）。"
};

const metricCopy = {
  "en": {
    "complete_rc": {
      "label": "Fraction passing all RC checks",
      "title": "Reference-control passage",
      "description": "RC requires an eligible sequence with a positive target–control margin and reference-gate passage. A value of 0.6 means 60% of sequences meet all three conditions.",
      "insight": "Retrieved proteins have high target scores but fail the reference gate. Their complete-RC passage rate is therefore zero."
    },
    "mrr": {
      "label": "Average reciprocal target rank · MRR",
      "title": "Mean reciprocal target rank",
      "description": "Each sequence is scored against all 260 descriptions. First place contributes 1 and second contributes 1/2. Tenth place contributes 1/10. MRR averages these values across sequences.",
      "insight": "Retrieval has the highest MRR in this comparison alongside complete reference overlap. Target ranking measures preference among functions."
    },
    "reference_gate": {
      "label": "Fraction passing the reference check",
      "title": "Reference-gate passage",
      "description": "After a completed search, a sequence passes if no returned hit exceeds 0.5 identity. No-hit results also pass and retain their no-hit status. A value of 0.9 means 90% pass.",
      "insight": "Unconditioned models often pass the reference gate while ranking their assigned target poorly. No-hit describes this search’s outcome and leaves identity unmeasured."
    }
  },
  "zh": {
    "complete_rc": {
      "label": "同时通过 RC 各项检查的比例",
      "title": "参考控制通过率",
      "description": "RC 要求序列资格合格、目标与对照的得分差为正，并通过参考门槛。0.6 表示 60% 的序列同时满足三项条件。",
      "insight": "检索蛋白的目标得分较高，但未通过参考门槛，因此完整 RC 通过率为零。"
    },
    "mrr": {
      "label": "目标排名的平均倒数 · MRR",
      "title": "平均目标倒数排名",
      "description": "每条序列与全部 260 条描述比较。目标排第 1 记 1，第 2 记 1/2，第 10 记 1/10，再对序列求平均。",
      "insight": "检索基线在这项比较中 MRR 最高，同时与参考库完全重合。目标排名衡量的是不同功能之间的偏好。"
    },
    "reference_gate": {
      "label": "通过参考序列检查的比例",
      "title": "参考门槛通过率",
      "description": "完成搜索后，返回命中的一致率均不超过 0.5，或没有返回命中，即通过参考门槛。无命中时保留“未检出”状态。0.9 表示 90% 通过。",
      "insight": "无功能条件模型常能通过参考门槛，但指定目标的排名较低。“未检出”记录的是本次搜索结果，一致率仍未测得。"
    }
  }
};
const systems = [
  ['retrieval','Known-protein retrieval','检索已知蛋白'],['cfpgen','CFP-Gen','CFP-Gen'],['esm3_cond','ESM3 · with labels','ESM3 · 有功能标签'],
  ['esm3','ESM3 · no labels','ESM3 · 无功能标签'],['progen2','ProGen2 · no labels','ProGen2 · 无功能标签'],['protgpt2','ProtGPT2 · no labels','ProtGPT2 · 无功能标签']
];
const translatable = [...document.querySelectorAll('[data-i18n]')];
const english = Object.fromEntries(translatable.map(el => [el.dataset.i18n, el.innerHTML]));
let language = new URLSearchParams(location.search).get('lang') === 'zh' ? 'zh' : 'en';
let activeMetric = 'complete_rc';
const languageButton = document.querySelector('#language');
const copyButton = document.querySelector('#copy-code');

function renderChart() {
  const copy = metricCopy[language][activeMetric];
  document.querySelector('#chart-label').textContent = copy.label;
  document.querySelector('#metric-title').textContent = copy.title;
  document.querySelector('#metric-description').textContent = copy.description;
  document.querySelector('#metric-insight').textContent = copy.insight;
  const chart = document.querySelector('#result-chart');
  chart.replaceChildren();
  const summaries = [];
  for (const [key, en, zh] of systems) {
    const record = GROVE_DATA.keyword[key];
    const value = record[activeMetric];
    const label = language === 'zh' ? zh : en;
    const row = document.createElement('div');
    row.className = 'chart-row'; row.dataset.system = key;
    const name = document.createElement('div'); name.className = 'chart-name'; name.textContent = label;
    const count = document.createElement('small'); count.textContent = language === 'zh' ? `${record.n} 条序列记录` : `${record.n} sequence rows`; name.append(count);
    const track = document.createElement('div'); track.className = 'bar-track'; track.setAttribute('aria-hidden','true');
    const bar = document.createElement('div'); bar.className = 'bar'; bar.style.width = `${value * 100}%`; track.append(bar);
    const number = document.createElement('span'); number.className = 'bar-value'; number.textContent = value.toFixed(3);
    row.append(name,track,number); chart.append(row);
    summaries.push(`${label}: ${value.toFixed(3)}, n=${record.n}`);
  }
  chart.setAttribute('aria-label',`${copy.label}. ${summaries.join('; ')}`);
  document.querySelectorAll('[data-metric]').forEach(button => button.setAttribute('aria-pressed',String(button.dataset.metric === activeMetric)));
}

function setLanguage(next, updateURL = false) {
  language = next;
  document.documentElement.lang = next === 'zh' ? 'zh-CN' : 'en';
  translatable.forEach(el => { el.innerHTML = next === 'zh' ? chinese[el.dataset.i18n] ?? english[el.dataset.i18n] : english[el.dataset.i18n]; });
  languageButton.textContent = next === 'zh' ? 'EN' : '中文';
  languageButton.setAttribute('aria-label',next === 'zh' ? 'Switch to English' : '切换到中文');
  document.querySelector('nav').setAttribute('aria-label',next === 'zh' ? '主导航' : 'Main navigation');
  document.querySelector('.metric-controls').setAttribute('aria-label',next === 'zh' ? '结果指标' : 'Result metric');
  if (updateURL) {
    const url = new URL(location.href);
    if (next === 'zh') url.searchParams.set('lang','zh'); else url.searchParams.delete('lang');
    history.replaceState(null,'',url);
  }
  renderChart();
  renderWorkedExample(next);
}

languageButton.hidden = false;
document.querySelector('.metric-controls').hidden = false;
languageButton.addEventListener('click',()=>setLanguage(language === 'en' ? 'zh' : 'en',true));
document.querySelectorAll('[data-metric]').forEach(button => button.addEventListener('click',()=>{activeMetric = button.dataset.metric; renderChart();}));
if (navigator.clipboard?.writeText) {
  copyButton.hidden = false;
  copyButton.addEventListener('click', async () => {
    const status = document.querySelector('#copy-status');
    try {
      await navigator.clipboard.writeText(document.querySelector('#replay-code').textContent);
      copyButton.textContent = language === 'zh' ? '已复制' : 'Copied';
      status.textContent = language === 'zh' ? '复现命令已复制。' : 'Replay commands copied.';
    } catch {
      copyButton.textContent = language === 'zh' ? '请手动复制' : 'Select to copy';
      status.textContent = language === 'zh' ? '无法访问剪贴板，请选择并复制代码。' : 'Clipboard unavailable. Select and copy the code manually.';
    }
    setTimeout(()=>{copyButton.textContent=language==='zh'?'复制':'Copy';},2500);
  });
}
setLanguage(language);
