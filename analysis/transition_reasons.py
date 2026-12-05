"""Observation -> treatment transitions: who, when, recorded reasons.

python3 -I transition_reasons.py <data.csv> <dictionary.csv>
Prints aggregate counts only (no patient codes).
"""
import sys, csv, collections, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ntm_common import load, transitions, transition_date, date, species, SITES

data, dic = sys.argv[1], sys.argv[2]
ev = load(data)
tr = transitions(ev)
choices = {}
for x in list(csv.reader(open(dic, encoding='utf-8-sig')))[1:]:
    if x[5]:
        choices[x[0]] = dict(c.strip().split(',', 1) for c in x[5].split('|') if ',' in c)
print('observation group', sum(1 for e in ev.values() if e['v1_arm_1']['observe_or_treat_group'] == '0'))
print('transitioned', len(tr))
reason = collections.Counter(); sub = collections.Counter(); nore = 0
for s in tr:
    b = ev[s]['v1_arm_1']
    r = b.get('start_treatment_reason', '')
    if r:
        reason[choices['start_treatment_reason'][r].strip()] += 1
    else:
        nore += 1
    for f in ('start_tx_symptom', 'start_tx_afs', 'start_tx_followup_afs', 'start_tx_image', 'start_tx_followup_image'):
        for code, lab in choices.get(f, {}).items():
            if b.get(f'{f}___{code.strip()}') == '1':
                sub[f'{f}:{lab.strip()}'] += 1
print('reason recorded', sum(reason.values()), 'missing', nore)
for k, v in reason.most_common():
    print(' ', k, v)
for k, v in sub.most_common():
    print('  sub', k, v)
print('start_treatment flag at baseline', collections.Counter(ev[s]['v1_arm_1'].get('start_treatment') for s in tr))
print('sites', collections.Counter(SITES[ev[s]['v1_arm_1']['hospital_site']] for s in tr))
print('species', collections.Counter(species(ev[s]['v1_arm_1']) for s in tr))
days = []
for s in tr:
    d0 = date(ev[s]['v1_arm_1']['date_enrolled']); d1 = transition_date(ev[s])
    if d0 and d1 and d1 >= d0:
        days.append((d1 - d0).days)
print('days to transition (n=%d)' % len(days), sorted(days))
