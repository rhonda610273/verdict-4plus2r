"""Aspergillus IgG (A. fumigatus and A. niger) at baseline: high (>=40 mgA/L) vs low.

python3 -I aspergillus_igg.py <data.csv>
Prints aggregate tables only.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ntm_common import load, num, species
from stats import mw, fisher, q

ev = load(sys.argv[1])
B = {s: e['v1_arm_1'] for s, e in ev.items()}
CUT = 40


def m6(s):
    b = B[s]; v = ev[s].get('v2_arm_1')
    if b['ntm_sputumculture_initial'] != '1' or not v or v.get('ntm_sputumculture_initial_v2') not in ('0', '1'):
        return None
    return v['ntm_sputumculture_initial_v2'] == '0'


def binrow(lab, hi, lo, fn, valid=lambda b: True):
    a = [B[s] for s in hi if valid(B[s])]; c = [B[s] for s in lo if valid(B[s])]
    x = sum(bool(fn(b)) for b in a); y = sum(bool(fn(b)) for b in c)
    p = fisher(x, len(a) - x, y, len(c) - y)
    print(f'  {lab:24s} {x}/{len(a)}（{100*x/max(len(a),1):.0f}） {y}/{len(c)}（{100*y/max(len(c),1):.0f}） p={p:.3f}')


def controw(lab, hi, lo, f):
    a = [num(B[s][f]) for s in hi if num(B[s][f]) is not None]; c = [num(B[s][f]) for s in lo if num(B[s][f]) is not None]
    print(f'  {lab:24s} {q(a)} n={len(a)}  {q(c)} n={len(c)}  p={mw(a, c):.3f}')


def compare(field, label):
    has = [s for s in B if num(B[s][field]) is not None]
    hi = [s for s in has if num(B[s][field]) >= CUT]; lo = [s for s in has if num(B[s][field]) < CUT]
    print(f'\n=== {label}: tested {len(has)}, high {len(hi)}, low {len(lo)} ===')
    controw('age', hi, lo, 'age')
    binrow('female', hi, lo, lambda b: b['sex'] == '0')
    controw('BMI', hi, lo, 'bmi')
    binrow('bronchiectasis', hi, lo, lambda b: b['bronchiectasis'] == '1')
    binrow('asthma', hi, lo, lambda b: b['asthma'] == '1')
    binrow('COPD', hi, lo, lambda b: b['copd'] == '1')
    controw('FEV1 %pred', hi, lo, 'prefev1pred')
    binrow('smear+', hi, lo, lambda b: b['afs_initial'] == '1', lambda b: b['afs_initial'] in ('0', '1'))
    binrow('MAC only', hi, lo, lambda b: species(b) == 'MAC')
    binrow('MABC only', hi, lo, lambda b: species(b) == 'MABC')
    binrow('CT any cavity', hi, lo, lambda b: b.get('ct_imagepattern___0') == '1' or b.get('ct_imagepattern___1') == '1')
    controw('CXR Brixia', hi, lo, 'cxr_radiolographic_socre')
    binrow('treatment group', hi, lo, lambda b: b['observe_or_treat_group'] == '1')
    for g, gl in (('1', 'treated'), ('0', 'observed'), (None, 'all')):
        a = [m6(s) for s in hi if (g is None or B[s]['observe_or_treat_group'] == g) and m6(s) is not None]
        c = [m6(s) for s in lo if (g is None or B[s]['observe_or_treat_group'] == g) and m6(s) is not None]
        x, y = sum(a), sum(c)
        print(f'  6m conversion {gl:9s} high {x}/{len(a)}（{100*x/max(len(a),1):.0f}） low {y}/{len(c)}（{100*y/max(len(c),1):.0f}） p={fisher(x,len(a)-x,y,len(c)-y):.3f}')
    for g, gl in (('1', 'treated'),):
        for spc in ('MAC', 'MABC'):
            a = [m6(s) for s in hi if B[s]['observe_or_treat_group'] == g and species(B[s]) == spc and m6(s) is not None]
            c = [m6(s) for s in lo if B[s]['observe_or_treat_group'] == g and species(B[s]) == spc and m6(s) is not None]
            print(f'  6m conversion {gl}-{spc:5s} high {sum(a)}/{len(a)} low {sum(c)}/{len(c)} p={fisher(sum(a),len(a)-sum(a),sum(c),len(c)-sum(c)):.3f}')
    return set(hi), set(has)


fh, ft = compare('aspergillus_fumigatus_igg', 'A. fumigatus IgG')
nh, nt = compare('a_niger_igg', 'A. niger IgG')
both = ft & nt
print(f'\n=== overlap (both tested n={len(both)}) ===')
print('  fum high & niger high', len(fh & nh & both), '| fum high only', len((fh - nh) & both),
      '| niger high only', len((nh - fh) & both), '| both low', len(both - fh - nh))
# Spearman correlation
xs = [num(B[s]['aspergillus_fumigatus_igg']) for s in both]; ys = [num(B[s]['a_niger_igg']) for s in both]
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
rx, ry = rank(xs), rank(ys); mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry)); sx = sum((a - mx) ** 2 for a in rx) ** .5; sy = sum((b - my) ** 2 for b in ry) ** .5
print('  Spearman rho', round(cov / (sx * sy), 2))
print('  niger values: median', q(ys))
anyhi = (fh | nh) & both
print(f'\n=== either >=40 among both-tested: {len(anyhi)} ===')
for g, gl in (('1', 'treated'), ('0', 'observed')):
    a = [m6(s) for s in anyhi if B[s]['observe_or_treat_group'] == g and m6(s) is not None]
    c = [m6(s) for s in both - anyhi if B[s]['observe_or_treat_group'] == g and m6(s) is not None]
    print(f'  6m conversion {gl:9s} either-high {sum(a)}/{len(a)} both-low {sum(c)}/{len(c)} p={fisher(sum(a),len(a)-sum(a),sum(c),len(c)-sum(c)):.3f}')
