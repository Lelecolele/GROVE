/* All translations are local, reviewed page copy. No visitor data is collected. */
const chinese = {
  skip:'跳转到正文',navOverview:'工作概览',navMethod:'方法',navResults:'结果',navResources:'资源',accepted:'已接收论文',
  heroTitle:'目标特异性，<br>还是<em>参考重叠？</em>',heroSubtitle:'重新思考<br>功能条件蛋白质设计的评估',heroDescription:'高分可能来自不同原因。<br>GROVE 让分数背后的证据清晰可见。',viewCode:'查看项目代码',paperSource:'论文源码',
  visualLabel:'超越单一分数',specLabel:'功能规格',specText:'我们希望实现的功能。',illustration:'示意性序列片段',referenceShort:'参考<br>控制',rankingShort:'同任务<br>目标排序',referenceQuestion:'优于固定对照。<br>低于参考相似度阈值。',rankingQuestion:'指定的目标功能。<br>与所有备选规格比较。',vectorLabel:'分别报告证据。<br>形成诊断向量。',domain:'蛋白质设计 · 评估 · 可复现性',discover:'了解这项工作',
  problemEyebrow:'评估中的归因缺口',problemTitle:'匹配得好，<br>只是故事的开始。',problemIntro:'蛋白质与文本的对齐分数衡量兼容程度，却无法单独解释序列为什么与描述匹配。GROVE 区分了容易被单一分数混淆的三种情况。',
  case1Label:'参考重叠',case1Title:'一个熟悉的答案。',case1Body:'精确检索可以获得高对齐分数和较好的目标排名，但其结果可能就是声明的参考数据库中的已有蛋白质。',case1Takeaway:'与目标兼容，并不意味着独立于已知参考。',
  case2Label:'非特异性兼容',case2Title:'不同，但为了什么？',case2Body:'无条件生成模型可以通过参考相似度门槛，却仍无法从其他功能规格中区分出自己的指定目标。',case2Takeaway:'远离参考，并不意味着具有目标特异性。',
  case3Label:'功能条件生成',case3Title:'针对目标的证据。',case3Body:'在 ESM3 配对比较中，InterPro 条件同时改善了参考控制和目标排序，也增加了与已知参考的相似性。',case3Takeaway:'同时报告提升与相应的权衡。',
  methodEyebrow:'GROVE 框架',methodTitle:'两项审计。<br>更清晰的解释。',methodIntro:'GROVE 为每个候选序列报告诊断向量。结构质量与注释匹配作为辅助证据单独保留。',
  rcTitle:'参考控制',rcBody:'候选序列是否比固定对照更偏向指定功能，同时又不与声明的参考蛋白过于相似？',rcFormula:'序列合格 <span>∩</span> 正的目标–对照差值 <span>∩</span> 通过参考门槛',
  rankTitle:'同任务目标排序',rankBody:'使用同一个评分器，将指定功能与同任务全部备选规格比较，它排在什么位置？',rankFormula:'平均倒数排名 <span>·</span> Recall@5 <span>·</span> 自身目标排名中位数',figureCaption:'论文中的完整评估流程。',fullFigure:'查看完整大图',
  resultsEyebrow:'来自公开输出的证据',resultsTitle:'换一个指标，<br>看到不同的图景。',resultsIntro:'六个系统，共用包含 260 条关键词规格的排序池。切换指标，了解单一分数为何无法概括全部结果。',
  metricRC:'参考控制',metricMRR:'目标排序',metricGate:'参考门槛',chartRCLabel:'完整参考控制通过率',scale:'范围：0–1',chartFootnote:'各系统的候选数量与规格子集不同。这是诊断性比较，并非配对排行榜。',readingEyebrow:'如何解读结果',fullResults:'在 GitHub 查看完整表格与协议',
  pairedEyebrow:'配对比较',pairedTitle:'加入功能条件后，什么发生了变化？',pairedIntro:'ESM3 的 <strong>210 对匹配功能规格</strong>：比较无条件输出与 InterPro 条件输出。',pairedRC:'完整 RC',pairedMRR:'目标排序 MRR',to1:'至',to2:'至',rcCI:'配对差值 Δ = +0.138<br>95% bootstrap CI [0.057, 0.219]',mrrCI:'配对差值 Δ = +0.131<br>95% bootstrap CI [0.092, 0.171]',
  pairedNote:'参考门槛通过率从 0.991 降至 0.876。目标特异性提升伴随着更高的参考相似性；该比较并非完全匹配参数与长度的干预实验。<a href="https://github.com/Lelecolele/GROVE/blob/main/data/processed/grove_esm3_conditioned_matched_audit.json">查看配对审计。</a>',
  scopeEyebrow:'公开的评估范围',scopeTitle:'每项结果，有迹可循。',scopeIntro:'仓库保留与论文对应的处理后数据表、评分入口、分析脚本和图形生成代码。',scopeRows:'候选记录<br>来自三个评估范围',scopeKeyword:'关键词规格<br>包含 195 条不同文本',scopeDescription:'描述引导规格<br>对应 900 条候选记录',
  resourceEyebrow:'探索与复现',resourceTitle:'从论文，<br>走向证据。',resourceIntro:'在 CPU 上重放保留结果。重新运行模型评分需要另行配置模型与参考资源。',repoTitle:'GitHub 仓库',repoDescription:'代码、处理后数据与复现工具',sourceTitle:'论文与补充材料',sourceDescription:'已公开的 LaTeX 源码与论文图表',guideTitle:'复现指南',guideDescription:'运行命令、预期检查与 bootstrap 约定',codeHeading:'CPU 复现 · PYTHON 3.10+',copy:'复制',codeNote:'验证器检查文件完整性，并在隔离副本中重放保留的分析。',
  boundariesEyebrow:'证据的解释边界',boundariesTitle:'让结论与证据相称。',boundary1:'参考距离取决于声明的数据库和搜索过程，不能证明全局新颖性。目标排序以功能规格行为单位，包含重复文本，并采用乐观并列处理。',boundary2:'评分器下的特异性、预测结构和注释匹配均不证明实际生物学功能。该发布支持保留数据的重放，并非独立的生物学验证。',limitationsLink:'阅读局限性与数据来源说明',publicationNote:'论文已被 AAAI 2027 接收。正式出版引用与 camera-ready PDF 将在可用后补充。',
  footerTagline:'看见分数背后的证据。',maintainer:'代码仓库与网页由 <a href="https://github.com/Lelecolele">Lelecolele</a> 维护。',issues:'问题与反馈',license:'代码：MIT',notices:'第三方权利声明'
};

Object.assign(chinese, {
  navOverview:'摘要', publicationTitle:'<span class="project-name">GROVE</span>：重新思考功能条件蛋白质设计的评估——<br class="title-break">目标特异性还是参考重叠？', maintainerLabel:'项目维护者', venue:'AAAI 2027 · 已接收', supplement:'补充材料', codeLink:'代码', dataLink:'数据',
  teaserCaption:'<strong>目标特异性与参考重叠是两个不同的问题。</strong> GROVE 分别报告两项互补审计，并将结构与注释证据作为独立的辅助信息保留。', abstractTitle:'摘要',
  abstractBody:'功能条件蛋白质设计将自然语言描述或本体术语等功能规格转化为预期承载相应功能的蛋白质序列。现有基准同时报告蛋白质–文本对齐、可折叠性、新颖性和多样性，但指标覆盖面广并不能解释高对齐分数的来源：它可能反映对目标功能的真实响应，也可能源于与参考数据库中已有蛋白质的相似性，或与多种功能规格的广泛兼容。在 PDFBench 的公开输出上，精确检索探针在两类任务的对齐指标上均超过了被评估的生成模型；与此同时，无条件蛋白质语言模型虽低于参考相似度阈值，却在同任务备选规格中将指定目标排在接近随机的位置。因此，去除近重复序列与建立目标特异性是不同的要求。我们提出 GROVE，通过两项互补审计构建候选级诊断向量。<em>参考控制</em>检查候选是否比固定对照更偏向其指定功能，同时不与声明的参考过于相似；<em>同任务目标排序</em>检查其指定功能是否在任务内优于其他备选规格。结构和注释证据作为独立辅助信息保留。InterPro 注释条件能够同时改善两项审计，而 GROVE 区分了单一分数容易混淆的三种情况：精确检索、远离参考但对功能规格不敏感的生成，以及评分器下与功能条件一致的表现。',
  methodTitle:'方法', methodSummary:'参考控制检查候选序列是否同时满足三个条件；目标排序检查指定功能能否从其他备选规格中脱颖而出。各项结果分别报告，不合并成单一的有效性分数。', resultsTitle:'实验结果', scopeTitle:'评估范围', resourceTitle:'复现与资源', boundariesTitle:'结论的适用范围',
  license:'GROVE 代码：MIT', templateLicense:'网页布局：CC BY-SA 4.0', templateCredit:'本页基于 <a href="https://github.com/eliahuhorwitz/Academic-project-page-template">Academic Project Page Template</a> 改编；该模板源自 <a href="https://nerfies.github.io/">Nerfies</a> 项目页。布局已针对 GROVE 调整。'
});

const metricCopy = {
  en: {
    complete_rc:{label:'Complete reference-control passage',title:'All three conditions matter.',description:'Complete reference control requires an eligible sequence, a positive target–control margin, and reference-gate passage for the same candidate.',insight:'Exact retrieval has strong target compatibility, but its reference overlap gives it zero complete RC.'},
    mrr:{label:'Own-target mean reciprocal rank (MRR)',title:'Which function does it favor?',description:'Each candidate is scored against all 260 keyword specifications. MRR averages the reciprocal rank of its own target; larger values indicate better ranks.',insight:'Exact retrieval has the strongest MRR here. Target ranking alone does not rule out reference overlap.'},
    reference_gate:{label:'Declared-reference gate passage (identity ≤ 0.5)',title:'Distance is not specificity.',description:'This is the fraction of candidates passing the declared reference-similarity gate. It is only one component of reference control.',insight:'Unconditioned models pass this gate frequently, yet have weak own-target rankings. No returned search hit is encoded as zero identity, not proof of global novelty.'}
  },
  zh: {
    complete_rc:{label:'完整参考控制通过率',title:'三个条件，缺一不可。',description:'同一候选序列需要同时满足序列合格、目标–对照差值为正，以及通过参考门槛，才算通过完整参考控制。',insight:'精确检索具有较强的目标兼容性，但由于参考重叠，其完整 RC 为零。'},
    mrr:{label:'自身目标的平均倒数排名（MRR）',title:'它更偏向哪种功能？',description:'每条候选序列都与全部 260 条关键词规格比较。MRR 是自身目标排名倒数的平均值；越大表示排名越靠前。',insight:'精确检索在这里拥有最高的 MRR。仅靠目标排序，无法排除参考重叠。'},
    reference_gate:{label:'声明的参考门槛通过率（identity ≤ 0.5）',title:'距离不等于特异性。',description:'该指标表示通过声明的参考相似度门槛的候选比例，只是参考控制的一个组成部分。',insight:'无条件模型经常通过这一门槛，但自身目标排名较弱。完成搜索后未返回命中时记为零相似度，并不证明全局新颖性。'}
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
