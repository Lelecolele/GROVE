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
  "paperVersion": "论文更新 · 2026 年 12 月 3 日",
  "paperSource": "结果出处",
  "supplement": "实验详情",
  "codeLink": "代码",
  "dataLink": "数据",
  "teaserCaption": "<strong>论文中的完整流程图。</strong>图中把输入、RC 与目标排名、逐条结果记录连接起来。结构预测和候选序列的注释匹配提供补充信息，不参与 RC 或目标排名的计算。",
  "fullFigure": "查看完整大图",
  "abstractTitle": "一分钟了解 GROVE",
  "abstractBody": "功能条件蛋白质设计将功能规格映射为蛋白质序列。基准通常报告对齐、可折叠性、新颖性和多样性，但这些指标无法将高对齐分数归因于目标响应、参考重叠，或与多种规格的兼容性。在 PDFBench 的公开输出上，精确检索在两类任务的对齐指标上均超过被评估的生成模型。相反，无条件蛋白质语言模型大多通过参考门槛，却将指定功能排在接近随机的位置。我们提出 GROVE，以两项互补审计形成候选级诊断向量：参考控制联合检查相对于固定对照的目标偏好与声明的参考门槛；同任务目标排序将指定功能与完整任务池比较。结构与注释证据作为辅助诊断单独保留。InterPro 条件在两个评分器和独立的三随机种子生成实验中改善了平均目标排名，但参考控制的增益取决于参考数据库、搜索设置与对照文本。GROVE 区分精确检索、远离参考但对规格不敏感的生成，以及评分器下与功能条件一致的证据，而不把计算诊断视为生物学验证。",
  "methodTitle": "给 GROVE 什么，能得到什么？",
  "methodIntro": "评估分成两部分：综合检查（论文中称参考控制，RC）要求几个条件同时满足；目标排名则把指定功能与任务列表中的全部功能比较。解读一条序列时，需要把这两部分的结果一起看。",
  "rcTitle": "综合检查 RC：同时满足三个条件",
  "rcBody": "先检查序列长度和氨基酸字符是否合格；再要求目标功能的得分高于事先选定的另一条描述（对照）；最后搜索指定的参考数据库，要求返回结果中没有序列超过一致率阈值。三项都通过，RC 才通过。",
  "rcFormula": "基本格式合格 <span>且</span> 目标得分高于对照 <span>且</span> 参考序列检查通过",
  "rankTitle": "目标功能在所有备选功能中排第几？",
  "rankBody": "对同一条序列，给预先固定的任务列表中每条功能描述打分，找到目标的位置。目标可能赢过 RC 的那一条对照，却仍排在许多其他功能后面；反过来，目标排得靠前，也不能排除它与已知序列很接近。",
  "rankFormula": "MRR 将名次换成分数：第 1 名记 1，第 2 名记 1/2，第 10 名记 1/10，再对各序列求平均，越大越好。Recall@5 是目标进入前五的比例。",
  "methodSummary": "比较前固定评分模型、对照、备选功能列表、数据库和阈值。RC 统计保留所有预先选定的序列；格式不合格、无法计算得分差或搜索未完成，都记为未通过。功能排名使用全部得分，并列时取较前名次，也不会先筛掉 RC 未通过的序列。完成搜索后没有命中，可以通过参考检查，但记录为“未检出”，不能写成实测相似度为零。",
  "resultsTitle": "用这些检查，我们发现了什么？",
  "resultsIntro": "我们把 GROVE 用在已有的蛋白质设计结果和新增生成实验上。核心发现是：匹配分数高、与已知序列重合少、目标排名好，这三件事并不总是一起出现。下面的比较说明了为什么要分别报告它们。",
  "calibrationTitle": "已知蛋白也可以拿到高分",
  "calibrationBody": "在 131 个关键词任务中，直接检索已知蛋白的平均匹配得分为 10.73，高于生成模型 CFP-Gen 的 7.50。但所有检索结果都因为与参考库重合而未通过 RC。这个对照说明：高匹配分本身不足以支持“生成了不同于已知参考的序列”这一判断。",
  "gapTitle": "没检出过近序列，目标排名也可能很低",
  "gapBody": "在对 780 条 CFP-Gen 输出的分析中，620 条通过参考序列检查。但其中只有 154 条（24.8%）把目标功能排进前五。也就是说，即使通过了参考检查，评分模型仍可能更偏向其他功能。",
  "tradeoffTitle": "提供功能标签，有助于目标排名",
  "tradeoffBody": "在主要实验中，给模型提供功能标签后，目标的平均排名得分得到改善。但 RC 的改善并不稳定：更换参考库、提高检索灵敏度或换用更难区分的对照，增益可能消失或反转。",
  "metricRC": "综合检查 RC",
  "metricMRR": "功能排名 MRR",
  "metricGate": "参考序列检查",
  "chartRCLabel": "同时通过 RC 各项检查的比例",
  "scale": "数值范围：0–1",
  "chartFootnote": "图中是原始六系统比较：任务列表共 260 条描述（195 条不同文本），各系统覆盖的任务子集和序列数量不同。图里的 CFP-Gen 使用 260 条输出，与上方 780 条输出的分析分开。此图用于比较评估信号，不能据此排出模型的总体优劣。设置：ProTrek、循环位移 +7 对照、PDFBench 参考库、一致率阈值 0.5。",
  "readingEyebrow": "如何解读结果",
  "fullResults": "查看完整结果与评估设置",
  "pairedEyebrow": "同一批任务：有、无功能标签的比较",
  "pairedTitle": "以 ESM3 为例，看变化有多大",
  "pairedIntro": "ESM3 是蛋白质生成模型。这里取它<strong>已有输出中的 210 对</strong>，比较生成时提供 InterPro 功能标签与不提供标签的情况，每对对应同一任务。这是单独做的配对比较，所用输出与上方六系统图中的选择不同。",
  "pairedRC": "RC 通过比例",
  "to1": "至",
  "rcCI": "提升 +0.138，即 13.8 个百分点<br>95% 自助重采样置信区间 [0.057, 0.224]",
  "pairedMRR": "目标排名得分 MRR",
  "to2": "至",
  "mrrCI": "提升 +0.131<br>95% 自助重采样置信区间 [0.092, 0.171]",
  "pairedNote": "目标得分高于对照的比例从 0.509 升至 0.724，参考序列检查的通过比例却从 0.991 降至 0.876。这批较早的输出只确认任务相同，未确认生成设置与序列长度相同。采用 ProTrek、循环位移 +7 对照、原始 PDFBench 搜索和 0.5 一致率阈值。上方置信区间采用当前主文表格。<a href=\"EVIDENCE.md\">查看数据来源及与历史估计的区别。</a>",
  "extendedTitle": "换一批任务或评分模型，还能看到提升吗？",
  "extendedIntro": "我们还用 ProTrek 和 ProteinCLAP 两个“序列—功能”评分模型重复比较。主要的 ESM3 实验，以及生成模型 ZymCTRL 的正确与打乱功能标签比较，都在两种评分下显示平均目标排名得分改善。但另一项 16 任务 ESM3 测试仍不确定，不少 ESM3 序列也高度重复；排名改善本身不能说明序列质量已经过关。",
  "studyColumn": "实验设置",
  "study0": "<strong>较早的 ESM3 输出</strong><small>210 对，相同任务</small>",
  "study1": "<strong>ESM3：三个随机种子</strong><small>205 个任务 × 3 个随机种子 · 615 对</small>",
  "study2": "<strong>ESM3：来自 CARE 的任务</strong><small>64 个任务 × 2 个随机种子 · 128 对</small>",
  "study3": "<strong>ZymCTRL：正确与打乱的酶功能标签</strong><small>64 个任务 × 2 个随机种子 · 128 对</small>",
  "study4": "<strong>另一项 ESM3 测试</strong><small>16 个任务 × 3 个随机种子 · 结论不确定</small>",
  "seedDesign": "新的 205 任务 ESM3 实验中，每对输出使用相同的模型权重、随机状态、长度、采样温度与生成步数。生成前排除了 5 个毒素活性任务。计算置信区间时按任务重采样，同一任务的三个随机种子始终放在一起。",
  "complexityNote": "<strong>序列重复问题仍需解决。</strong>无功能标签时的 431/615 条输出、有标签时的 117/615 条输出，单一氨基酸都占到了至少 90%。剔除任一侧达到这一标准的配对后，剩下 115 个任务、153 对序列。各任务等权时，ProTrek / ProteinCLAP 的 ΔMRR 仍为 +0.2057 [0.1478, 0.2676] / +0.0981 [0.0590, 0.1425]。这项分析是在看到数据后补做的，也改变了比较对象，不能据此证明提升的原因。",
  "externalNote": "CARE 任务的 ESM3 实验和 ZymCTRL 实验都使用固定的 137 条酶功能（EC）描述。ZymCTRL 比较正确标签与打乱的标签，生成长度可能不同；任务集是在查看先导结果后扩充的，因此置信区间用于描述这次实验，不作为预先设定检验的确认结果。单独的 16 任务 ESM3 结果仍不确定。",
  "sensitivityTitle": "换一个参考库，结论可能改变",
  "sensitivityIntro": "我们固定同一批 615 对 ESM3 序列，只改变参考蛋白的搜索设置。在 PDFBench 参考集中提高搜索灵敏度后，RC 增益变得不确定；在 Swiss-Prot 数据库中使用更灵敏的搜索后，增益甚至反向。序列并没有变，变化的是检查所依据的参考信息。",
  "protocolColumn": "数据库与搜索设置",
  "protocol0": "PDFBench · 原始搜索",
  "protocol1": "PDFBench · 更灵敏的搜索",
  "protocol2": "Swiss-Prot · 原始搜索",
  "protocol3": "Swiss-Prot · 更灵敏的搜索",
  "searchSettings": "原始搜索的灵敏度参数为 5.7，最多返回 5 个命中；更灵敏的搜索使用 7.5，最多返回 300 个。PDFBench 含 6,006 条参考序列，所用 Swiss-Prot 版本含 575,503 条。一致率阈值始终保持为 0.5。",
  "hardControlNote": "选择哪条功能描述作对照，也会影响结果。对较早的 210 对序列，把循环位移 +7 对照换成语义更接近的功能描述后，ProTrek/PDFBench 下的 RC 增益从 +13.81 个百分点变为 −0.95 个百分点 [−9.52, 7.62]。完整功能列表的排名不使用这条单独的对照，因此排名不受这次替换影响。",
  "scopeTitle": "这些结果用了多少数据？",
  "scopeIntro": "下面是不同实验的数据规模。部分任务相互重叠，生成的序列也不同，不能简单相加成为一个总样本量，也不能合成统一的模型排行榜。",
  "scopeRows": "原始比较中的功能描述数<br>195 条不同文本；CFP-Gen 分别分析了 260 行与 780 行输出",
  "scopeKeyword": "三随机种子 ESM3 实验的任务数<br>615 对，共 1,230 条生成序列",
  "scopeDescription": "每项外部任务实验的任务数<br>两个随机种子；固定比较 137 条酶功能描述",
  "resourceTitle": "查看论文、代码和数据",
  "resourceIntro": "想核对某个结论，可以先看“结果出处”；想动手了解指标，可以用公开仓库重新计算示例数据表。下方命令使用已保存的结果，不会生成新蛋白或为你自己的序列重新评分。本页依据 2026 年 12 月 3 日论文，公开复现流程尚未覆盖全部后续实验。",
  "repoTitle": "GitHub 仓库",
  "repoDescription": "代码、处理后数据与复现工具",
  "sourceTitle": "已公开的 LaTeX 源码",
  "sourceDescription": "较早版本的论文；后续结果请查看上方的来源说明",
  "guideTitle": "复现指南",
  "guideDescription": "怎样运行代码、怎样核对输出",
  "codeHeading": "重新计算已公开数据表 · PYTHON 3.10+",
  "copy": "复制",
  "codeNote": "检查程序会核对文件完整性，并在临时副本中重新运行已保留的分析。",
  "boundariesEyebrow": "如何使用这些结论",
  "boundariesTitle": "评分改善之后，仍需要实验验证",
  "boundary1": "在指定数据库中没检出过近的序列，不等于这条序列从未出现过。功能排名也取决于提供的描述列表；列表保留了重复文本，并列时按较前名次计分。",
  "boundary2": "匹配得分、预测结构和已有功能注释提供的是计算证据。它们不能确认生成蛋白在实验中真的有用，也不能证明其生成来源，或排除训练数据中出现过它。本研究没有新增湿实验来验证所生成的 ESM3 或 ZymCTRL 序列。",
  "limitationsLink": "阅读局限性与数据来源说明",
  "publicationNote": "论文已被 AAAI 2027 接收，结果依据 2026 年 12 月 3 日版本。此处提供结果来源说明和公开代码，暂未提供公开论文 PDF 和正式出版引用。",
  "maintainer": "代码仓库与网页由 <a href=\"https://github.com/Lelecolele\">Lelecolele</a> 维护。",
  "issues": "问题与反馈",
  "license": "GROVE 代码：MIT",
  "templateLicense": "网页布局：CC BY-SA 4.0",
  "templateCredit": "本页基于 <a href=\"https://github.com/eliahuhorwitz/Academic-project-page-template\">Academic Project Page Template</a> 改编；该模板源自 <a href=\"https://nerfies.github.io/\">Nerfies</a> 项目页。布局已针对 GROVE 调整。",
  "evidenceResourceTitle": "论文摘录与结果来源",
  "evidenceResourceBody": "核对本页数字的出处，查看当前论文与补充材料的相关摘录",
  "overviewProblem": "<strong>我们希望模型根据功能要求生成蛋白质。</strong>生成的是一串氨基酸序列；另一个评分模型会估计它与目标功能描述有多匹配。高分看起来不错，但已知蛋白也可能拿到同样的高分，而且这条序列对其他功能的得分可能更高。",
  "overviewAnswer": "<strong>GROVE 是一套评估这些序列的方法。</strong>它检查序列与指定数据库中的已知蛋白有多相似，以及目标功能的得分是否高于其他功能。每条序列都会保留各项检查结果，帮助研究者判断：这个匹配高分究竟提供了哪些支持，还缺少哪些支持。",
  "overviewLimit": "比较生成模型或生成设置时，研究者就能看清：分数提高的同时，目标排名有没有改善，与已知序列的重合有没有增加。这些是计算层面的比较，实际功能仍需要实验验证。",
  "exampleLabel": "用一个例子理解问题 · 并非实验结果",
  "exampleTitle": "同样是高分，检查结果可能很不同",
  "exampleBody": "假设目标是“分解某种糖”，下面几条序列与这个目标的匹配分数都很高。把参考序列和其他功能一起看，就可能发现以下情况。",
  "formalAbstract": "展开论文摘要",
  "protocolDetails": "展开具体规则：怎样算通过、并列和缺失结果",
  "glossaryTitle": "这些指标怎么看？",
  "glossaryRC": "RC 通过率：多少序列同时过了三项检查？",
  "glossaryRCBody": "每条序列分别记录 RC 是否通过，RC 通过率再统计全部序列中通过的比例；0.633 表示 63.3% 通过。各项检查结果也会保留，便于查清是哪里未通过或未完成。它不是生物学实验成功的概率。",
  "glossaryMRR": "MRR：把目标名次换成得分",
  "glossaryMRRBody": "目标排第 1 得 1 分，第 2 得 1/2 分，第 10 得 1/10 分，再求平均。数值越大越好；0.152 既不是 15.2% 的准确率，也不能直接换算为平均名次 1/0.152。",
  "glossaryRef": "参考序列检查：与指定数据库比较",
  "glossaryRefBody": "这里的阈值为 0.5：本次搜索返回的命中，其比对区域内相同氨基酸的比例都不能超过 50%。完成搜索后没有命中也算通过，但仍记录为“未检出”。结论只适用于所用数据库和搜索设置。",
  "glossaryDelta": "Δ 与置信区间：变化多少，有多不确定",
  "glossaryDeltaBody": "Δ 表示两种条件的差值，ΔMRR 为正说明平均排名得分提高。方括号是对数据重采样得到的 95% 置信区间；如果跨过零，这项分析还无法给出明确的变化方向。百分点表示比例的绝对变化：50% 到 60% 是增加 10 个百分点。",
  "pairedTakeaway": "加入功能标签后，RC 通过率从 49.5% 升至 63.3%，MRR 从 0.021 升至 0.152；但单独的参考序列检查通过率从 99.1% 降至 87.6%。综合检查通过得更多，并不代表其中每一项都改善了。因此，RC 的增益要结合各项检查结果和评估设置来理解。",
  "pairedDetails": "展开这项比较的设置与局限",
  "rankingDetails": "展开完整比较结果与不确定性",
  "rankingTableGuide": "ESM3 各行计算“有功能标签减去无标签”，ZymCTRL 计算“正确标签减去打乱标签”。ΔMRR 为正，表示前一种条件的平均目标排名得分更高。括号内是逐项、按任务重采样的 95% 置信区间。各研究使用不同的任务列表，增幅大小不能用来给生成模型排名。",
  "sensitivityDetails": "展开数据库与搜索设置的对照结果",
  "sensitivityTableGuide": "对同一批 615 对 ESM3 输出，表中计算“有功能标签的 RC 通过率减去无标签的通过率”，单位为百分点（pp）。正数表示更多序列通过，负数表示更少。括号内为按整个任务重采样得到的 95% 区间。对照采用循环位移 +7，一致率阈值为 0.5。",
  "projectPurpose": "一套蛋白质设计评估方法：检查生成结果是否在评分上更偏向指定功能，以及与已知序列有多接近。",
  "caseKnownTitle": "与已知序列很接近",
  "caseKnownFacts": "<strong>参考搜索：</strong>检出很接近的序列<br><strong>目标功能：</strong>排名靠前",
  "caseKnownMeaning": "评分支持目标功能，但序列也与已知蛋白很接近。需要同时报告这两点；仅凭相似不能判断它是怎样产生的。",
  "caseWeakTitle": "没检出过近序列，但目标排名低",
  "caseWeakFacts": "<strong>参考搜索：</strong>本次搜索未检出过近序列<br><strong>目标功能：</strong>排在其他功能后面",
  "caseWeakMeaning": "参考检查通过了，但评分更偏向其他功能。目标的绝对得分即使很高，也还没有体现出对它的区分度。",
  "caseSupportedTitle": "两方面都提供支持",
  "caseSupportedFacts": "<strong>参考搜索：</strong>本次搜索未检出过近序列<br><strong>目标功能：</strong>排名靠前",
  "caseSupportedMeaning": "在当前评分模型、任务列表和数据库下，两方面的结果都较好。完整评估还包括下一节介绍的基本格式与对照检查，实际功能仍需实验验证。",
  "inputsTitle": "需要准备",
  "inputsBody": "生成的氨基酸序列及各自的目标功能；一份固定的备选功能描述列表；已知蛋白参考库；以及比较前选定的评分模型和搜索设置。",
  "outputsTitle": "得到逐条结果记录",
  "outputsBody": "基本格式是否合格、目标功能与预先选定的另一种功能（对照）的得分差、参考命中或“未检出”结果，以及目标功能的名次。由此可以定位哪项未通过、哪项尚未完成。",
  "usefulness": "<strong>用途是查清一次比较中哪些指标变好了、哪些没有。</strong>某种生成设置得分更高时，查看这些逐项结果，就能把“改进了什么”的依据说清楚，并找到需要继续检查的地方。GROVE 评估已有输出，本身不负责生成序列。",
  "modelRoles": "下图中，CFP-Gen、ESM3、ProGen2 和 ProtGPT2 负责生成序列；“检索已知蛋白”直接选取已有序列作为对照；ProTrek 负责给序列与描述评分。切换指标，可以看同一批输出的不同方面。",
  "studyTerms": "详情中的几个名称：InterPro 提供用作生成标签的蛋白质功能注释；CARE 是一项外部比较的任务来源；EC 标签表示酶功能类别；随机种子控制一次生成的随机过程，多个种子用于在不同随机抽样下重复任务。",
  "takeawayTitle": "GROVE 最终让评估多回答了什么？",
  "takeawayBody": "匹配分数告诉你：在某个评分模型看来，序列与描述有多匹配。GROVE 进一步给出与其他功能的比较、与已知序列的比对，以及未通过检查的具体原因。这样就能分别报告对目标功能的偏好和与参考库的重合，并说清这些判断依赖的数据库与评分设置。",
  "navExample": "完整例子",
  "workedTitle": "跟着一条序列，完整走一遍 GROVE",
  "workedNotice": "<strong>教学示意，不是实验结果。</strong>下面的序列、功能描述、得分和参考搜索结果均为虚构，用来演示计算过程。网页不会调用模型或搜索数据库。",
  "workedInputTitle": "1. 准备序列，以及希望它实现的功能",
  "workedCandidate": "<strong>候选序列 S001：</strong>一条 80 个氨基酸的教学序列。<strong>目标功能：</strong>“分解淀粉”。",
  "workedSequenceNote": "每个字母代表一个氨基酸。这串虚构字符不代表已设计成功或经实验确认能分解淀粉的蛋白。",
  "workedSettings": "<strong>先固定规则，再看结果。</strong>允许 20 种标准氨基酸字母，长度范围设为 40–400；固定一个评分模型和下方的 6 条功能描述；在看分数前选定“转运糖类”为对照；固定参考库 R-demo、搜索设置，并将一致率阈值设为 50%。",
  "workedSetupNote": "R-demo 和这 6 条描述只用于教学。实际评估要记录评分模型、数据库版本与搜索参数；这里的 6 条描述不是论文中的 260 条任务列表。",
  "workedChecksTitle": "2. 逐项完成 RC 的三项检查",
  "workedBasicTitle": "基本格式",
  "workedBasicText": "80 个字母都在允许范围内，长度也合格。<strong>通过。</strong>这只检查格式，不判断能否折叠或实现功能。",
  "workedMarginTitle": "目标与固定对照比较",
  "workedMarginText": "“分解淀粉”得分 0.72，“转运糖类”得分 0.48。得分差大于零，<strong>通过。</strong>这一项只要求目标高于预先选定的对照。",
  "workedReferenceTitle": "搜索固定参考库",
  "workedSwitchLabel": "只改变假设的参考搜索结果",
  "workedOptionBase": "已完成 · 最高一致率 32%",
  "workedOptionClose": "已完成 · 最高一致率 82%",
  "workedOptionNoHit": "已完成 · 没有返回命中",
  "workedOptionIncomplete": "搜索尚未完成",
  "workedSwitchHint": "序列和 6 个得分都不变。观察参考检查、RC 与下方解读怎样一起变化。",
  "workedRankingTitle": "3. 把目标放进完整功能列表中排名",
  "workedRankingIntro": "让同一条序列与全部 6 条描述分别评分，再按得分排序。这些虚构的匹配分数不是概率：0.72 不表示有 72% 的功能成功率。",
  "workedFunction0": "分解蛋白质",
  "workedFunction1": "分解淀粉 · 目标",
  "workedFunction2": "分解脂肪",
  "workedFunction3": "结合 DNA",
  "workedFunction4": "转运糖类 · 固定对照",
  "workedFunction5": "结合氧气",
  "workedRankingRead": "<strong>目标在 6 条描述中排第 2。</strong>它高于固定对照，但“分解蛋白质”的得分更高。因此，RC 通过并不等于目标功能排名第一。",
  "workedOutputTitle": "4. 保留完整记录，再解释它说明了什么",
  "workedFieldCandidate": "序列 / 格式检查",
  "workedFieldMargin": "目标 − 对照",
  "workedFieldReference": "参考搜索记录",
  "workedFieldRC": "RC 综合结果",
  "workedFieldRank": "目标名次 / 名次倒数",
  "workedFieldRecall": "是否进入前 5",
  "workedAggregation": "<strong>从一条到一批：</strong>对每条序列的 RC（0 或 1）取平均，得到 RC 通过率；对名次倒数取平均，得到 MRR；对是否进入前 5（0 或 1）取平均，得到 Recall@5。这里的 0.50 是这条序列的名次倒数，不是一批序列的 MRR，也不是成功概率。",
  "workedNextStep": "这份记录帮助你决定接下来检查什么：换更难区分的对照功能、检查结论对参考库与评分模型是否稳健，再通过实验检验实际功能。GROVE 把这些尚未解决的问题明确留下来。",
  "workedExpand": "展开完整例子",
  "workedCollapse": "收起完整例子"
};

const metricCopy = {
  "en": {
    "complete_rc": {
      "label": "Fraction passing all RC checks",
      "title": "How many sequences pass all three checks?",
      "description": "A sequence must meet the basic length and amino-acid rules, score higher for the requested function than for the fixed control, and pass the reference check. A value of 0.6 means 60% pass.",
      "insight": "The retrieved sequences match the reference database, so their RC pass rate is zero even though their target scores are high. RC pass rate summarizes all three checks; the other tabs show target ranking and the reference component separately."
    },
    "mrr": {
      "label": "Average reciprocal target rank · MRR",
      "title": "Does the requested function rank near the top?",
      "description": "Each sequence is scored against all 260 descriptions. First place gets 1, second gets 1/2, tenth gets 1/10; MRR averages those values. Higher is better.",
      "insight": "Direct retrieval has the highest MRR here. That is compatible with using known proteins: target ranking alone says nothing about reference overlap."
    },
    "reference_gate": {
      "label": "Fraction passing the reference check",
      "title": "Did the search find a close known sequence?",
      "description": "This is the fraction with no returned reference hit above the 0.5 identity threshold after a completed search. A value of 0.9 means 90% pass this check.",
      "insight": "Models given no function label often pass this check but rank their target poorly. No returned hit means “not found by this search”; it does not prove that a sequence is new."
    }
  },
  "zh": {
    "complete_rc": {
      "label": "同时通过 RC 各项检查的比例",
      "title": "有多少序列同时过了三项检查？",
      "description": "序列需要满足基本长度和氨基酸字符要求，目标功能得分高于固定对照，并通过参考序列检查。例如，0.6 表示 60% 的序列同时通过。",
      "insight": "检索到的序列与参考库重合，因此即使目标得分很高，RC 通过率仍为零。RC 统计三项条件同时满足的比例；另外两个标签分别展示目标排名和单独的参考检查。"
    },
    "mrr": {
      "label": "目标排名的平均倒数 · MRR",
      "title": "目标功能是否排在前面？",
      "description": "每条序列都与 260 条功能描述比较。目标排第 1 得 1 分，第 2 得 1/2 分，第 10 得 1/10 分，再取平均；越大越好。",
      "insight": "直接检索的 MRR 在这里最高。这与它使用已知蛋白并不矛盾：目标排名本身并不反映与参考库的重合程度。"
    },
    "reference_gate": {
      "label": "通过参考序列检查的比例",
      "title": "这次搜索有没有检出过近的已知序列？",
      "description": "完成搜索后，返回的参考命中都不超过 0.5 一致率阈值，或没有返回命中，就通过这一项检查。例如，0.9 表示 90% 通过。",
      "insight": "不接收功能标签的模型也经常通过这项检查，但目标功能可能排得很低。“未检出”只表示这次搜索没找到，不能证明序列从未出现过。"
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
