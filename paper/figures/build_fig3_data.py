"""Rebuild the Figure 3 scatter table and verify it reproduces the published stats.

Published in the paper: n=451, Spearman rho = 0.54, 130/451 (28.8%) in opposing
median-split quadrants, split 65 / 65, classes Clean (250) / Repetitive (201).
"""
import csv
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROC = ROOT / 'data' / 'processed'


def load(name):
    return list(csv.DictReader((PROC / name).open(encoding='utf-8')))


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


subset = {r['cand_id']: r for r in load('grove_w1_subset_lg.csv')}
protrek = {r['cand_id']: r for r in load('grove_w1_protrek_lg.csv')}

fold = {}
for f in ('grove_w1_fold_lg_s0.csv', 'grove_w1_fold_lg_s1.csv'):
    for r in load(f):
        fold[r['cand_id']] = r

rows = []
for cid, s in subset.items():
    p = protrek.get(cid)
    fo = fold.get(cid)
    if not p or not fo:
        continue
    pl, pt = fnum(fo.get('plddt_mean')), fnum(p.get('protrek_true'))
    if pl is None or pt is None:
        continue
    rows.append({
        'cand_id': cid,
        'plddt': pl,
        'protrek': pt,
        'rep': int(str(s.get('is_repetitive', '0')).strip() or 0),
    })

print('joined rows          :', len(rows))
print('clean / repetitive   :',
      sum(1 for r in rows if not r['rep']), '/',
      sum(1 for r in rows if r['rep']))


def spearman(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        rk = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk
    rx, ry = ranks(xs), ranks(ys)
    mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den


xs = [r['plddt'] for r in rows]
ys = [r['protrek'] for r in rows]
rho = spearman(xs, ys)
mx, my = st.median(xs), st.median(ys)
q_hi_lo = sum(1 for r in rows if r['plddt'] > mx and r['protrek'] <= my)
q_lo_hi = sum(1 for r in rows if r['plddt'] <= mx and r['protrek'] > my)
opp = q_hi_lo + q_lo_hi

print('Spearman rho         : %.4f   (paper: 0.54)' % rho)
print('median pLDDT/ProTrek : %.4f / %.4f' % (mx, my))
print('opposing quadrants   : %d  (%.2f%%)   (paper: 130, 28.8%%)'
      % (opp, 100.0 * opp / len(rows)))
print('   high pLDDT, low aln : %d   (paper: 65)' % q_hi_lo)
print('   low pLDDT, high aln : %d   (paper: 65)' % q_lo_hi)

out = Path(__file__).with_name('fig3_points.dat')
with out.open('w', encoding='utf-8', newline='') as fh:
    fh.write('plddt protrek rep\n')
    for r in rows:
        fh.write('%.4f %.4f %d\n' % (r['plddt'], r['protrek'], r['rep']))
print('wrote', out.name)
