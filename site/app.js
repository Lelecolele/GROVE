/* Local bilingual page copy. No visitor data is collected. */
const chinese = {
  "skip": "跳转到正文",
  "navOverview": "摘要",
  "navMethod": "方法",
  "navResults": "结果",
  "navResources": "资源",
  "publicationTitle": "<span class=\"project-name\">GROVE</span>：重新思考功能条件蛋白质设计的评估——<br class=\"title-break\">目标特异性还是参考重叠？",
  "maintainerLabel": "项目维护者",
  "venue": "AAAI 2027 · 已接收",
  "paperVersion": "论文更新 · 2026 年 12 月 3 日",
  "paperSource": "论文证据",
  "supplement": "补充证据",
  "codeLink": "代码",
  "dataLink": "数据",
  "teaserCaption": "<strong>目标特异性与参考重叠是两个不同的问题。</strong> GROVE 分别报告两项互补审计，并将结构与注释证据作为独立的辅助信息保留。",
  "fullFigure": "查看完整大图",
  "abstractTitle": "摘要",
  "abstractBody": "功能条件蛋白质设计将功能规格映射为蛋白质序列。基准通常报告对齐、可折叠性、新颖性和多样性，但这些指标无法将高对齐分数归因于目标响应、参考重叠，或与多种规格的兼容性。在 PDFBench 的公开输出上，精确检索在两类任务的对齐指标上均超过被评估的生成模型。相反，无条件蛋白质语言模型大多通过参考门槛，却将指定功能排在接近随机的位置。我们提出 GROVE，以两项互补审计形成候选级诊断向量：参考控制联合检查相对于固定对照的目标偏好与声明的参考门槛；同任务目标排序将指定功能与完整任务池比较。结构与注释证据作为辅助诊断单独保留。InterPro 条件在两个评分器和独立的三随机种子生成实验中改善了平均目标排名，但参考控制的增益取决于参考数据库、搜索设置与对照文本。GROVE 区分精确检索、远离参考但对规格不敏感的生成，以及评分器下与功能条件一致的证据，而不把计算诊断视为生物学验证。",
  "methodTitle": "方法",
  "methodIntro": "GROVE 为每个候选序列报告诊断向量。结构质量与注释匹配作为辅助证据单独保留。",
  "rcTitle": "参考控制",
  "rcBody": "候选序列是否比固定对照更偏向指定功能，同时又不与声明的参考蛋白过于相似？",
  "rcFormula": "序列合格 <span>∩</span> 正的目标–对照差值 <span>∩</span> 通过参考门槛",
  "rankTitle": "同任务目标排序",
  "rankBody": "使用同一个评分器，将指定功能与同任务全部备选规格比较，它排在什么位置？",
  "rankFormula": "平均倒数排名 <span>·</span> Recall@5 <span>·</span> 自身目标排名中位数",
  "methodSummary": "比较前固定评分器、对照映射、文本池、参考库与阈值。完整 RC 的分母保留所有预先指定的候选；序列不合格、差值未定义或搜索未完成均记为未通过。排序要求完整的 K 个分数，并列时取较优名次，且不按 RC 通过与否筛选。完成搜索后的 no-hit 可通过操作性门槛，但必须保留为独立的未解析结果，不能解释成实测零相似度。",
  "resultsTitle": "原始队列结果",
  "resultsIntro": "六个系统共用 260 条关键词规格（195 条不同文本）。原始诊断性比较与下方新增实验分别展示。",
  "calibrationTitle": "对齐分数偏向精确检索",
  "calibrationBody": "在 131 个关键词规格上，精确检索的对齐均分为 10.73，CFP-Gen 为 7.50，但所有检索参考均未通过完整 RC。",
  "gapTitle": "远离参考仍可能缺乏目标区分度",
  "gapBody": "780 条 CFP-Gen 输出中有 620 条通过参考门槛，但其中仅 154 条（24.8%）将自身目标排入前五。",
  "tradeoffTitle": "排序与 RC 可以呈现不同变化",
  "tradeoffBody": "条件生成在被测评分器下改善平均目标排名；更强搜索与更难对照则可能消除或逆转完整 RC 的增益。",
  "metricRC": "参考控制",
  "metricMRR": "目标排序",
  "metricGate": "参考门槛",
  "chartRCLabel": "完整参考控制通过率",
  "scale": "范围：0–1",
  "chartFootnote": "原始六系统关键词队列；ProTrek、循环 +7 对照、PDFBench 参考库、0.5 identity 阈值。候选数量与规格子集不同，不能视为配对排行榜。",
  "readingEyebrow": "如何解读结果",
  "fullResults": "在 GitHub 查看完整表格与协议",
  "pairedEyebrow": "原始任务配对队列",
  "pairedTitle": "条件生成在原始设置下改善 RC",
  "pairedIntro": "<strong>210 对历史 ESM3 输出</strong>，共用 260 条关键词文本。采用 ProTrek、循环 +7 对照、原始 PDFBench 搜索与 0.5 identity 阈值。",
  "pairedRC": "完整 RC",
  "to1": "至",
  "rcCI": "配对差值 Δ = +0.138<br>95% bootstrap CI [0.057, 0.224]",
  "pairedMRR": "目标排序 MRR",
  "to2": "至",
  "mrrCI": "配对差值 Δ = +0.131<br>95% bootstrap CI [0.092, 0.171]",
  "pairedNote": "正差值比例从 0.509 升至 0.724，参考门槛通过率则从 0.991 降至 0.876。历史输出仅确认任务配对，未确认解码设置与长度相同。上方区间采用当前主文表格。<a href=\"EVIDENCE.md\">查看论文来源及与历史估计的区别。</a>",
  "extendedTitle": "跨评分器与任务的排序证据",
  "extendedIntro": "报告配对 ΔMRR 及逐项 95% 任务聚类 bootstrap 区间。各研究采用自己的文本池与比较条件，不能将这些效应视为跨生成模型排行榜。",
  "studyColumn": "研究与范围",
  "study0": "<strong>历史 ESM3</strong><small>210 对任务匹配输出</small>",
  "study1": "<strong>三随机种子 ESM3</strong><small>205 个任务 × 3 个种子 · 615 对</small>",
  "study2": "<strong>CARE 衍生任务 ESM3</strong><small>64 个任务 × 2 个种子 · 128 对</small>",
  "study3": "<strong>ZymCTRL：正确与打乱 EC 条件</strong><small>64 个任务 × 2 个种子 · 128 对</small>",
  "study4": "<strong>单独的 ESM3 比较</strong><small>16 个任务 × 3 个种子 · 结论不确定</small>",
  "seedDesign": "新的 205 任务 ESM3 实验在配对内固定权重、随机状态、长度、温度与解码步数；生成前排除 5 个毒素活性任务，重采样时将同一任务的三个种子保留在一起。",
  "complexityNote": "<strong>序列质量仍是局限。</strong>431/615 条无条件输出与 117/615 条条件输出中，单一残基占比至少为 90%。排除任一侧达到该标准的配对后剩余 115 个任务的 153 对；按任务等权的 ΔMRR 在 ProTrek / ProteinCLAP 下仍为 +0.2057 [0.1478, 0.2676] / +0.0981 [0.0590, 0.1425]。这一事后筛选改变了研究群体，不能分离复杂度的因果效应。",
  "externalNote": "CARE 衍生任务 ESM3 与 ZymCTRL 使用固定的 137 条 EC 文本池。ZymCTRL 比较正确与打乱的标签，允许实际长度不同，并在查看先导结果后扩展任务，因此区间仅作描述性解释。16 任务 ESM3 比较仍保留为不确定结果。",
  "sensitivityTitle": "完整 RC 取决于声明的协议",
  "sensitivityIntro": "同一批 615 对 ESM3 输出，循环 +7 对照，identity 阈值 0.5。报告条件减去无条件的完整 RC 差值（百分点，pp）及 95% 任务聚类区间。",
  "protocolColumn": "参考库 / 搜索",
  "protocol0": "PDFBench · 原始",
  "protocol1": "PDFBench · 高灵敏度",
  "protocol2": "Swiss-Prot · 原始",
  "protocol3": "Swiss-Prot · 高灵敏度",
  "searchSettings": "原始搜索：灵敏度 5.7、最多 5 个命中；高灵敏度搜索：7.5、最多 300 个命中。PDFBench 含 6,006 条参考序列，固定 Swiss-Prot 快照含 575,503 条，比较时保持阈值不变。",
  "componentTitle": "低相似度命中与 no-hit 是不同证据",
  "componentBody": "在高灵敏度 Swiss-Prot 搜索下，两个评分器的 RC 差值均分解为 <strong>低相似度命中贡献 +11.38 pp − no-hit 贡献 23.90 pp = −12.52 pp</strong>。每个分量仍要求序列合格且差值为正，分母均为每侧全部 615 条输出。no-hit 不是实测零相似度，也不能直接相加各分量的置信区间端点。",
  "hardControlNote": "对照选择也会独立影响结果：在历史 210 对中，将循环 +7 替换为单个语义困难对照，会使 ProTrek 在 PDFBench 下的 RC 增益从 +13.81 pp 变为 −0.95 pp [−9.52, 7.62]。完整文本池排序不使用抽样对照，因此不会随这种对照替换而改变。",
  "supportTitle": "补充分析与已有测量数据检查",
  "rulesTitle": "不同筛选规则保留不同候选",
  "rulesBody": "在历史 210 对中，ProTrek 固定对照 RC 分别保留 133/210 条条件输出与 104/210 条无条件输出；前五排名加相同门槛则分别保留 36/210 与 3/210。这是探索性的筛选差异比较，生成条件标签不是生物学真值。",
  "fpbaseTitle": "FPbase：发射类别评分器校准",
  "fpbaseBody": "独立的 619 条荧光蛋白序列构成 81 个序列簇与 6 个发射类别。按序列等权的 MRR：ProTrek 为 0.6730 [0.5199, 0.7727]，ProteinCLAP 为 0.4679 [0.3678, 0.5347]；按类别等权的 MRR 为 0.4927 / 0.3685，均匀随机排名的 MRR 为 0.4083。数据仅覆盖已获取的子集，类别不均衡且训练重叠未知。",
  "brightnessTitle": "已发表 GFP 设计：筛选提升尚不确定",
  "brightnessBody": "回顾性分析使用 264 条已发表设计的实测亮度，在 6 个背景×实验板分层内分别选取前 20%。完整排名筛选在 ProTrek / ProteinCLAP 下的亮度百分位提升为 +3.17 [−2.80, 11.95] / +3.06 [−6.45, 9.28] 个百分点，区间均包含零。相对于三个匹配野生型、采用 0.5 阈值的位置 identity 门槛不保留任何候选；此参考范围不同于 MMseqs2 审计。未新增湿实验测量。",
  "evidenceLink": "<a href=\"EVIDENCE.md\">查看来源映射、论文内容摘录与估计说明</a> · <a href=\"evidence.json\">下载结构化证据快照</a>",
  "scopeTitle": "分开报告队列与分母",
  "scopeIntro": "各研究的任务存在重叠，候选集合也不同。不能将样本量相加视为一个独立队列，也不能合成总体生成模型排行榜。",
  "scopeRows": "原始关键词文本池<br>195 条不同文本；分别分析 260 行与 780 行 CFP-Gen 队列",
  "scopeKeyword": "三随机种子 ESM3 任务<br>615 对，共 1,230 条生成输出",
  "scopeDescription": "每项外部研究的任务数<br>两个种子；固定 137 条 EC 文本池",
  "resourceTitle": "复现与资源",
  "resourceIntro": "网页依据 2026 年 12 月 3 日的论文快照更新。CPU 重放覆盖仓库已发布的历史数据表；新增论文比较另见证据快照，不能把旧版复现命令当作全部新增实验的复现。",
  "repoTitle": "GitHub 仓库",
  "repoDescription": "代码、处理后数据与复现工具",
  "sourceTitle": "已发布的论文源码",
  "sourceDescription": "仓库中的较早快照；本页新增内容见当前论文证据",
  "guideTitle": "复现指南",
  "guideDescription": "运行命令、预期检查与 bootstrap 约定",
  "codeHeading": "CPU 复现 · PYTHON 3.10+",
  "copy": "复制",
  "codeNote": "验证器检查文件完整性，并在隔离副本中重放保留的分析。",
  "boundariesEyebrow": "证据的解释边界",
  "boundariesTitle": "结论的适用范围",
  "boundary1": "参考距离取决于声明的数据库和搜索过程，不能证明全局新颖性。目标排序以功能规格行为单位，包含重复文本，并采用乐观并列处理。",
  "boundary2": "排序增益依赖评分器。已发表的荧光测量仅用于独立校准与回顾性筛选；没有新增湿实验验证所生成的 ESM3 或 ZymCTRL 候选。这些诊断不能证明生物学活性、从头设计来源或未出现在模型训练数据中。",
  "limitationsLink": "阅读局限性与数据来源说明",
  "publicationNote": "论文已被 AAAI 2027 接收。网页内容已同步至 2026 年 12 月 3 日论文；所附内容摘录不含作者及联系方式元数据，此处不提供未经确认的正式出版引用或公开论文 PDF。",
  "maintainer": "代码仓库与网页由 <a href=\"https://github.com/Lelecolele\">Lelecolele</a> 维护。",
  "issues": "问题与反馈",
  "license": "GROVE 代码：MIT",
  "templateLicense": "网页布局：CC BY-SA 4.0",
  "templateCredit": "本页基于 <a href=\"https://github.com/eliahuhorwitz/Academic-project-page-template\">Academic Project Page Template</a> 改编；该模板源自 <a href=\"https://nerfies.github.io/\">Nerfies</a> 项目页。布局已针对 GROVE 调整。"
};

const metricCopy = {
  en: {
    complete_rc:{label:'Complete reference-control passage',title:'All three conditions matter.',description:'Complete reference control requires an eligible sequence, a positive target–control margin, and reference-gate passage for the same candidate.',insight:'Exact retrieval has strong target compatibility, but its reference overlap gives it zero complete RC.'},
    mrr:{label:'Own-target mean reciprocal rank (MRR)',title:'Which function does it favor?',description:'Each candidate is scored against all 260 keyword specifications. MRR averages the reciprocal rank of its own target; larger values indicate better ranks.',insight:'Exact retrieval has the strongest MRR here. Target ranking alone does not rule out reference overlap.'},
    reference_gate:{label:'Declared-reference gate passage (identity ≤ 0.5)',title:'Distance is not specificity.',description:'This is the fraction of candidates passing the declared reference-similarity gate. It is only one component of reference control.',insight:'Unconditioned models pass this gate frequently, yet have weak own-target rankings. A completed search with no returned hit is retained as no-hit, not measured zero identity or proof of global novelty.'}
  },
  zh: {
    complete_rc:{label:'完整参考控制通过率',title:'三个条件，缺一不可。',description:'同一候选序列需要同时满足序列合格、目标–对照差值为正，以及通过参考门槛，才算通过完整参考控制。',insight:'精确检索具有较强的目标兼容性，但由于参考重叠，其完整 RC 为零。'},
    mrr:{label:'自身目标的平均倒数排名（MRR）',title:'它更偏向哪种功能？',description:'每条候选序列都与全部 260 条关键词规格比较。MRR 是自身目标排名倒数的平均值；越大表示排名越靠前。',insight:'精确检索在这里拥有最高的 MRR。仅靠目标排序，无法排除参考重叠。'},
    reference_gate:{label:'声明的参考门槛通过率（identity ≤ 0.5）',title:'距离不等于特异性。',description:'该指标表示通过声明的参考相似度门槛的候选比例，只是参考控制的一个组成部分。',insight:'无条件模型经常通过这一门槛，但自身目标排名较弱。完成搜索后未返回命中时保留为 no-hit，不能记作实测零相似度，也不证明全局新颖性。'}
  }
};
const systems = [
  ['retrieval','Exact retrieval','精确检索'],['cfpgen','CFP-Gen','CFP-Gen'],['esm3_cond','ESM3 · InterPro','ESM3 · InterPro'],
  ['esm3','ESM3 · unconditioned','ESM3 · 无条件'],['progen2','ProGen2 · unconditioned','ProGen2 · 无条件'],['protgpt2','ProtGPT2 · unconditioned','ProtGPT2 · 无条件']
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
    const count = document.createElement('small'); count.textContent = language === 'zh' ? `${record.n} 条候选记录` : `${record.n} candidate rows`; name.append(count);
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
