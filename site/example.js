/* Teaching-only reference outcomes. No model or database is called. */
const workedReferenceCases = {
  base: { complete: true, identity: 0.32 },
  close: { complete: true, identity: 0.82 },
  noHit: { complete: true, identity: null },
  incomplete: { complete: false, identity: null }
};

function workedReferencePass(result) {
  return result.complete && (result.identity === null || result.identity <= 0.5);
}

const workedCaseCopy = {
  en: {
    base: {
      math: '32% ≤ 50%',
      check: 'The search completed. The highest identity among returned hits is 32%, below the 50% threshold. Pass.',
      record: 'Completed · max. identity 32% · pass',
      interpretation: "S001 passes RC: it meets the sequence rules and beats the control, with no returned reference hit above 50% identity. Its target ranks second because one alternative scores higher. The result describes target preference under the chosen evaluation settings. Starch-degrading activity remains untested."
    },
    close: {
      math: '82% > 50%',
      check: 'The search completed, but a returned reference hit has 82% identity. The reference check does not pass.',
      record: 'Completed · max. identity 82% · non-pass',
      interpretation: "RC is 0 because the 82% reference hit exceeds the threshold. The target still beats the control and ranks second. The record now shows both target preference and close reference overlap. Biological function and sequence origin require separate evidence."
    },
    noHit: {
      math: 'Completed · no hit',
      check: 'The completed search returned no hits, so the operational reference check passes. Identity remains “not measured”, not 0%.',
      record: 'Completed · no hit · identity not measured · pass',
      interpretation: "RC is 1 and the target ranks second. The completed search returned no hits. Record identity as unmeasured and retain the no-hit status; this search result leaves broader sequence novelty unresolved."
    },
    incomplete: {
      math: 'Search incomplete',
      check: 'Without a completed search, the reference check is unresolved. RC is recorded as 0, with the incomplete-search reason retained.',
      record: 'Incomplete · reference check unresolved',
      interpretation: "RC is recorded as 0 with the reason “search incomplete”. Reference overlap remains unresolved until the search finishes. All six function scores are available, so the target rank remains second."
    }
  },
  zh: {
    base: {
      math: '32% ≤ 50%',
      check: '搜索已完成。所有返回命中中的最高一致率是 32%，低于 50% 阈值，通过参考检查。',
      record: '已完成 · 最高一致率 32% · 通过',
      interpretation: "S001 通过 RC：序列资格合格，目标得分高于对照，返回命中的一致率均未超过 50%。目标排第 2，另有一种功能得分更高。这个结果反映当前评估设置下的目标偏好，淀粉降解活性仍未经实验检验。"
    },
    close: {
      math: '82% > 50%',
      check: '搜索已完成，但某个返回命中的一致率为 82%，超过阈值，参考检查不通过。',
      record: '已完成 · 最高一致率 82% · 未通过',
      interpretation: "82% 的参考命中超过阈值，因此 RC 为 0。目标仍高于固定对照、仍排第 2。记录同时显示目标偏好和较高的参考重合。实际功能与序列来源需另有证据。"
    },
    noHit: {
      math: '已完成 · 未检出',
      check: '搜索已完成但没有返回命中，按当前规则通过参考检查。一致率保留为“未测得”，不能填成 0%。',
      record: '已完成 · 未检出 · 一致率未测得 · 通过',
      interpretation: "RC 为 1，目标排第 2。搜索已完成且未返回命中，因此一致率保留为“未测得”，同时记录“未检出”状态。更广泛的序列新颖性仍待检验。"
    },
    incomplete: {
      math: '搜索未完成',
      check: '缺少完整搜索结果，参考检查尚无法判断。RC 按规则记为 0，同时保留“搜索未完成”这个原因。',
      record: '未完成 · 参考检查待定',
      interpretation: "RC 按规则记为 0，原因为“搜索未完成”。参考重合程度需等搜索完成后判断。6 个功能得分均已得到，因此目标名次仍为第 2。"
    }
  }
};

function renderWorkedExample(language) {
  const key = document.querySelector('#worked-reference-scenario').value;
  const result = workedReferenceCases[key];
  const copy = workedCaseCopy[language][key];
  const pass = workedReferencePass(result);
  const zh = language === 'zh';
  document.querySelector('#worked-reference-math').textContent = copy.math;
  document.querySelector('#worked-reference-check').textContent = copy.check;
  document.querySelector('#worked-reference-record').textContent = copy.record;
  document.querySelector('#worked-interpretation').textContent = copy.interpretation;
  document.querySelector('#worked-eligible').textContent = zh ? '格式通过' : 'eligible';
  document.querySelector('#worked-recall').textContent = zh ? '是 · 1' : 'Yes · 1';
  // Format and the positive target–control margin stay fixed in this example.
  const rc = document.querySelector('#worked-rc');
  rc.textContent = pass ? (zh ? '1 · 通过' : '1 · pass') : (zh ? '0 · 未通过' : '0 · non-pass');
  rc.dataset.outcome = pass ? 'pass' : result.complete ? 'nonpass' : 'incomplete';
}

document.querySelector('.worked-switch').hidden = false;
document.querySelector('#worked-reference-scenario').addEventListener('change', () => {
  renderWorkedExample(document.documentElement.lang === 'zh-CN' ? 'zh' : 'en');
});
