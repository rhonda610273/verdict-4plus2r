"""Observation group, not transitioned: who has a 6-month visit, who is not yet due, who is overdue.

python3 -I obs_followup_gap.py <data.csv> [cutoff YYYY-MM-DD]
"""
import sys, os, datetime as dt, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ntm_common import load, transitions, date, SITES

ev = load(sys.argv[1])
cut = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else dt.date(2026, 11, 5)
tr = transitions(ev)
obs = [s for s, e in ev.items() if e['v1_arm_1']['observe_or_treat_group'] == '0' and s not in tr]
has6 = [s for s in obs if 'v2_arm_1' in ev[s]]
rest = [s for s in obs if s not in has6]
notdue, overdue, nodate = [], [], []
for s in rest:
    d0 = date(ev[s]['v1_arm_1']['date_enrolled'])
    if not d0:
        nodate.append(s)
    elif (cut - d0).days < 182:
        notdue.append(s)
    else:
        overdue.append(s)
print('obs not transitioned', len(obs), '| with 6-month visit', len(has6), '| without', len(rest))
print('  enrolled <6 months before', cut, len(notdue))
print('  >=6 months, no 6-month form', len(overdue), collections.Counter(SITES[ev[s]['v1_arm_1']['hospital_site']] for s in overdue))
print('  no enrolment date', len(nodate))
