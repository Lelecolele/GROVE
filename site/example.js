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
      interpretation: 'S001 passes all three RC checks: valid format, target above control, and no returned reference hit above 50%. Its target ranks second, so one alternative scores higher. This supports a target preference over the chosen control under these settings; it does not confirm that the sequence breaks down starch.'
    },
    close: {
      math: '82% > 50%',
      check: 'The search completed, but a returned reference hit has 82% identity. The reference check does not pass.',
      record: 'Completed · max. identity 82% · non-pass',
      interpretation: 'RC becomes 0 because the reference check fails. The sequence still beats the control and ranks second: those scores did not change. Report the close reference match alongside the ranking; RC = 0 does not establish that the sequence lacks the requested function or show how it was produced.'
    },
    noHit: {
      math: 'Completed · no hit',
      check: 'The completed search returned no hits, so the operational reference check passes. Identity remains “not measured”, not 0%.',
      record: 'Completed · no hit · identity not measured · pass',
      interpretation: 'RC is 1 because the format and margin checks pass and the completed search returned no hits. Keep “no hit” in the record. This search found no match; it did not measure 0% identity or establish that the sequence is novel everywhere. Target rank stays second.'
    },
    incomplete: {
      math: 'Search incomplete',
      check: 'Without a completed search, the reference check is unresolved. RC is recorded as 0, with the incomplete-search reason retained.',
      record: 'Incomplete · reference check unresolved',
      interpretation: 'RC is recorded as 0 because the reference search is unfinished, not because a close match was found. Preserve this reason and complete the search before interpreting reference overlap. All six function scores are available, so target rank is still second and is reported separately.'
    }
  },
  zh: {
    base: {
      math: '32% ≤ 50%',
      check: '搜索已完成。所有返回命中中的最高一致率是 32%，低于 50% 阈值，通过参考检查。',
      record: '已完成 · 最高一致率 32% · 通过',
      interpretation: 'S001 同时通过三项 RC 检查：格式合格、目标高于对照、返回的参考命中均未超过 50% 一致率。但目标只排第 2，还有一种功能得分更高。这支持它在当前设置下相对所选对照更偏向目标，不能确认它真的能分解淀粉。'
    },
    close: {
      math: '82% > 50%',
      check: '搜索已完成，但某个返回命中的一致率为 82%，超过阈值，参考检查不通过。',
      record: '已完成 · 最高一致率 82% · 未通过',
      interpretation: '参考检查未通过，因此 RC 变为 0。目标仍高于对照、仍排第 2，因为功能得分没有改变。应把“与参考序列很接近”和排名同时报告；RC = 0 不能证明它没有目标功能，也不能说明它是怎样产生的。'
    },
    noHit: {
      math: '已完成 · 未检出',
      check: '搜索已完成但没有返回命中，按当前规则通过参考检查。一致率保留为“未测得”，不能填成 0%。',
      record: '已完成 · 未检出 · 一致率未测得 · 通过',
      interpretation: '格式与得分差都合格，完成的搜索也没有返回命中，因此 RC = 1。记录中应保留“未检出”：它表示这次搜索没找到，不表示测得了一致率为 0%，也不能证明序列在所有数据库中都是新的。目标仍排第 2。'
    },
    incomplete: {
      math: '搜索未完成',
      check: '缺少完整搜索结果，参考检查尚无法判断。RC 按规则记为 0，同时保留“搜索未完成”这个原因。',
      record: '未完成 · 参考检查待定',
      interpretation: 'RC 按规则记为 0，是因为搜索尚未完成，不是因为发现了过近的参考命中。要保留这个原因，完成搜索后再解读参考重合程度。6 个功能得分都已给出，因此目标仍排第 2，排名结果可以单独报告。'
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
