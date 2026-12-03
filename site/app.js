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
  "paperSource": "论文与结果",
  "supplement": "实验详情",
  "codeLink": "代码",
  "dataLink": "数据",
  "teaserCaption": "<strong>这些检查如何配合？</strong>完整流程分别记录已知序列的比对结果、目标功能的排名，以及结构和功能注释等辅助信息。",
  "fullFigure": "查看完整大图",
  "abstractTitle": "一分钟了解 GROVE",
  "abstractBody": "功能条件蛋白质设计将功能规格映射为蛋白质序列。基准通常报告对齐、可折叠性、新颖性和多样性，但这些指标无法将高对齐分数归因于目标响应、参考重叠，或与多种规格的兼容性。在 PDFBench 的公开输出上，精确检索在两类任务的对齐指标上均超过被评估的生成模型。相反，无条件蛋白质语言模型大多通过参考门槛，却将指定功能排在接近随机的位置。我们提出 GROVE，以两项互补审计形成候选级诊断向量：参考控制联合检查相对于固定对照的目标偏好与声明的参考门槛；同任务目标排序将指定功能与完整任务池比较。结构与注释证据作为辅助诊断单独保留。InterPro 条件在两个评分器和独立的三随机种子生成实验中改善了平均目标排名，但参考控制的增益取决于参考数据库、搜索设置与对照文本。GROVE 区分精确检索、远离参考但对规格不敏感的生成，以及评分器下与功能条件一致的证据，而不把计算诊断视为生物学验证。",
  "methodTitle": "对每条生成序列，做两项检查",
  "methodIntro": "评分模型会估计一条蛋白质序列与某段功能描述有多匹配。GROVE 结合这些得分和已知序列的检索结果，分别回答下面两个问题。",
  "rcTitle": "比对照更匹配目标，且未检出过近的已知序列吗？",
  "rcBody": "先把目标功能的得分，与事先选好的一条其他功能描述的得分比较；再到指定数据库中搜索相近序列。只有序列长度和氨基酸字符合格、目标得分更高、且本次搜索未检出超过一致率阈值的序列，才算通过参考控制（RC）。",
  "rcFormula": "基本格式合格 <span>＋</span> 目标得分高于对照 <span>＋</span> 未检出超过阈值的参考序列",
  "rankTitle": "目标功能在所有备选功能中排第几？",
  "rankBody": "把同一条序列与该任务的全部备选功能描述逐一评分，看看指定的目标功能排在第几。这能检查它是否在评分上更偏向目标，而不只是赢过某一条对照。",
  "rankFormula": "MRR 越大，目标通常排得越靠前；Recall@5 表示目标进入前五的比例。",
  "methodSummary": "比较前固定评分模型、对照、备选功能列表、数据库和阈值。RC 统计保留所有预先选定的序列；格式不合格、无法计算得分差或搜索未完成，都记为未通过。功能排名使用全部得分，并列时取较前名次，也不会先筛掉 RC 未通过的序列。完成搜索后没有命中，可以通过参考检查，但记录为“未检出”，不能写成实测相似度为零。",
  "resultsTitle": "高分可能漏掉什么？",
  "resultsIntro": "原始研究用六个系统和 260 条功能描述（其中 195 条不同文本）作比较。下面三个发现说明，只看匹配得分为什么还不够。",
  "calibrationTitle": "已知蛋白也可以拿到高分",
  "calibrationBody": "在 131 个关键词任务中，直接检索已知蛋白的平均匹配得分为 10.73，高于 CFP-Gen 的 7.50。但这些检索结果都因与参考库重合而未通过 RC。仅凭匹配高分，区分不了检索与生成。",
  "gapTitle": "没检出过近序列，目标排名也可能很低",
  "gapBody": "780 条 CFP-Gen 输出中，620 条通过了参考序列检查；但这 620 条里，只有 154 条（24.8%）把目标功能排进前五。通过参考检查，并不意味着评分上能区分目标功能。",
  "tradeoffTitle": "提供功能标签，有助于目标排名",
  "tradeoffBody": "在主要实验中，给模型提供功能标签后，目标的平均排名得分得到改善。但 RC 的改善并不稳定：更换参考库、提高检索灵敏度或换用更难区分的对照，增益可能消失或反转。",
  "metricRC": "综合检查 RC",
  "metricMRR": "功能排名 MRR",
  "metricGate": "参考序列检查",
  "chartRCLabel": "同时通过 RC 各项检查的比例",
  "scale": "数值范围：0–1",
  "chartFootnote": "各系统的序列数量和覆盖的任务子集不同，因此这张图用于理解指标差异，不能据此评出总体最好的生成模型。设置：ProTrek 评分、循环位移 +7 对照、PDFBench 参考库、一致率阈值 0.5。",
  "readingEyebrow": "如何解读结果",
  "fullResults": "查看完整结果与评估设置",
  "pairedEyebrow": "同一批任务：有、无功能标签的比较",
  "pairedTitle": "以 ESM3 为例，看变化有多大",
  "pairedIntro": "<strong>210 对已有的 ESM3 输出</strong>，比较提供 InterPro 功能标签与不提供标签的情况；每条序列都与 260 条功能描述比较。下方展示原始评估设置中的结果。",
  "pairedRC": "RC 通过比例",
  "to1": "至",
  "rcCI": "提升 +0.138，即 13.8 个百分点<br>95% 自助重采样置信区间 [0.057, 0.224]",
  "pairedMRR": "目标排名得分 MRR",
  "to2": "至",
  "mrrCI": "提升 +0.131<br>95% 自助重采样置信区间 [0.092, 0.171]",
  "pairedNote": "目标得分高于对照的比例从 0.509 升至 0.724，参考序列检查的通过比例却从 0.991 降至 0.876。这批较早的输出只确认任务相同，未确认生成设置与序列长度相同。采用 ProTrek、循环位移 +7 对照、原始 PDFBench 搜索和 0.5 一致率阈值。上方置信区间采用当前主文表格。<a href=\"EVIDENCE.md\">查看数据来源及与历史估计的区别。</a>",
  "extendedTitle": "换一批任务或评分模型，还能看到提升吗？",
  "extendedIntro": "主要的 ESM3 实验和 ZymCTRL 标签比较，在 ProTrek 与 ProteinCLAP 两个评分模型下都显示平均目标排名改善。但另一项仅含 16 个任务的 ESM3 实验仍无法得出明确结论，而且不少 ESM3 序列高度重复。排名提高本身不能说明序列质量已经过关。",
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
  "sensitivityIntro": "对同一批 615 对 ESM3 输出，提高 PDFBench 的检索灵敏度后，RC 的改善变得不确定；换成更灵敏的 Swiss-Prot 搜索后，差值甚至反向。因此，报告 RC 时必须同时说明用了什么数据库、怎样搜索。",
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
  "resourceIntro": "本页介绍 2026 年 12 月 3 日版本的论文。公开代码可重新计算较早发布的数据表；后续新增结果另有来源说明。下方命令并不覆盖全部新增实验。",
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
  "publicationNote": "论文已被 AAAI 2027 接收。本页依据 2026 年 12 月 3 日论文更新；所链接的内容摘录省略了联系方式，此处暂未提供正式出版引用和公开 PDF。",
  "maintainer": "代码仓库与网页由 <a href=\"https://github.com/Lelecolele\">Lelecolele</a> 维护。",
  "issues": "问题与反馈",
  "license": "GROVE 代码：MIT",
  "templateLicense": "网页布局：CC BY-SA 4.0",
  "templateCredit": "本页基于 <a href=\"https://github.com/eliahuhorwitz/Academic-project-page-template\">Academic Project Page Template</a> 改编；该模板源自 <a href=\"https://nerfies.github.io/\">Nerfies</a> 项目页。布局已针对 GROVE 调整。",
  "evidenceResourceTitle": "论文摘录与结果来源",
  "evidenceResourceBody": "核对本页数字的出处，查看当前论文与补充材料的相关摘录",
  "overviewProblem": "<strong>我们希望模型按指定功能设计蛋白质。</strong>生成序列与目标描述的匹配得分很高，看起来是个好消息。但直接从数据库找来的已知蛋白也可能拿到高分；一条生成序列也可能对许多其他功能都打高分。",
  "overviewAnswer": "<strong>GROVE 把两个问题分开检查：</strong>这条序列是否与已知参考序列过于相似？在评分模型看来，它是否比其他功能更匹配指定目标？把两者放在一起，才更容易解释高分意味着什么。",
  "overviewLimit": "这些检查帮助解读计算结果。蛋白质是否真的具备目标功能，仍需要实验验证。",
  "exampleLabel": "用一个例子理解问题 · 并非实验结果",
  "exampleTitle": "假设你希望它“分解某种糖”。",
  "exampleBody": "模型生成了一条序列，它与“分解某种糖”的匹配得分很高。GROVE 会继续问：这个目标的得分是否高于选定的对照，在其他功能中排得靠前吗？另外，数据库搜索是否返回了非常相似的已知序列？这些答案能帮助解释高分，但还不能说明蛋白质真的能分解糖。",
  "formalAbstract": "展开论文摘要",
  "protocolDetails": "展开具体规则：怎样算通过、并列和缺失结果",
  "glossaryTitle": "这些指标怎么看？",
  "glossaryRC": "RC：综合检查",
  "glossaryRCBody": "同时满足基本格式要求、目标得分高于对照、参考序列检查通过的比例。例如 0.633 表示 63.3% 通过；它不是蛋白质实验成功的概率。",
  "glossaryMRR": "MRR：把目标名次换成得分",
  "glossaryMRRBody": "目标排第 1 得 1 分，第 2 得 1/2 分，第 10 得 1/10 分，再求平均。数值越大越好；0.152 既不是 15.2% 的准确率，也不能直接换算为平均名次 1/0.152。",
  "glossaryRef": "参考序列检查：与指定数据库比较",
  "glossaryRefBody": "这里的阈值为 0.5：本次搜索返回的命中，其比对区域内相同氨基酸的比例都不能超过 50%。完成搜索后没有命中也算通过，但仍记录为“未检出”。结论只适用于所用数据库和搜索设置。",
  "glossaryDelta": "Δ 与置信区间：变化多少，有多不确定",
  "glossaryDeltaBody": "Δ 表示两种条件的差值，ΔMRR 为正说明平均排名得分提高。方括号是对数据重采样得到的 95% 置信区间；如果跨过零，这项分析还无法给出明确的变化方向。百分点表示比例的绝对变化：50% 到 60% 是增加 10 个百分点。",
  "pairedTakeaway": "加入功能标签后，RC 通过率从 49.5% 升至 63.3%，MRR 从 0.021 升至 0.152。这支持当前设置下的排名改善；参考检查方面的增益是否保留，还取决于下方展示的评估设置。",
  "pairedDetails": "展开这项比较的设置与局限",
  "rankingDetails": "展开完整比较结果与不确定性",
  "rankingTableGuide": "两列分别使用不同的评分模型。ΔMRR 为正表示前一种条件的目标平均排名得分更高。括号内为逐项 95% 置信区间，重采样时把同一任务的输出放在一起。各行的任务列表和比较条件不同，增幅大小不能用来评选更好的生成模型。",
  "sensitivityDetails": "展开数据库与搜索设置的对照结果",
  "sensitivityTableGuide": "对同一批 615 对 ESM3 输出，表中计算“有功能标签的 RC 通过率减去无标签的通过率”，单位为百分点（pp）。正数表示更多序列通过，负数表示更少。括号内为按整个任务重采样得到的 95% 区间。对照采用循环位移 +7，一致率阈值为 0.5。"
};

const metricCopy = {
  "en": {
    "complete_rc": {
      "label": "Fraction passing all RC checks",
      "title": "How many sequences pass all three checks?",
      "description": "A sequence must meet the basic length and amino-acid rules, score higher for the requested function than for the fixed control, and pass the reference check. A value of 0.6 means 60% pass.",
      "insight": "Direct retrieval scores well for the target, but its known sequences match the reference database. Its RC passage rate is therefore zero. RC is not a probability of experimental success."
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
      "insight": "直接检索已知蛋白可以取得较高的目标匹配分，但这些序列与参考库重合，因此 RC 通过率为零。RC 也不是实验成功的概率。"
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
