"""Shared loaders for NTMPD-TAIWAN REDCap exports.

Usage: pass the data CSV path; nothing here stores patient data.
"""
import csv, collections, re, datetime as dt

SITES = {'01': '北榮', '02': '部桃', '03': '台大', '07': '中榮', '09': '高醫', '18': '部台中'}
# follow-up visit events and their field suffixes (transition field suffix, other-field suffix)
VISITS = [('v2_arm_1', '', '_v2'), ('12v3_arm_1', '_v3', '_v3'),
          ('18v4_arm_1', '_v4', '_v4'), ('24v5_arm_1', '_v5', '_v5')]
STATUS_EVENT = '852886ad86_arm_1'          # 追蹤狀態 (ddcd) form
TX_EVENTS = ('3_arm_1', '3e72e62e9d_arm_1')  # treatment-only events


def load(path):
    """Return {study_id: {event_name: row_dict}} for enrolled patients."""
    r = list(csv.reader(open(path, encoding='utf-8-sig')))
    head = r[0]
    ev = collections.defaultdict(dict)
    for row in r[1:]:
        x = dict(zip(head, row))
        ev[x['study_id']][x['redcap_event_name']] = x
    return {s: e for s, e in ev.items() if e.get('v1_arm_1', {}).get('hospital_site')}


def num(v):
    return float(v) if re.fullmatch(r'\s*-?\d+(\.\d+)?\s*', v or '') else None


def date(v):
    try:
        return dt.date.fromisoformat((v or '').strip())
    except ValueError:
        return None


def species(b):
    mac, mab = b.get('ntm_species___0') == '1', b.get('ntm_species___1') == '1'
    return 'MAC' if mac and not mab else 'MABC' if mab and not mac else 'Mixed' if mac and mab else 'Other'


def transitions(ev):
    """Observation-group patients who later moved to treatment.

    Returns {study_id: [evidence, ...]} using: transition checkbox at a follow-up
    visit, group recorded as treatment at a follow-up visit, follow-up status
    '轉為治療組', or presence of a treatment-only event.
    """
    out = {}
    for s, e in ev.items():
        if e['v1_arm_1']['observe_or_treat_group'] != '0':
            continue
        why = []
        for evn, suf, suf2 in VISITS:
            x = e.get(evn)
            if not x:
                continue
            if x.get('transition_treatmentgroup' + suf + '___1') == '1':
                why.append('trans_' + evn)
            if x.get('observe_or_treat_group' + suf2) == '1':
                why.append('grp_' + evn)
        if e.get(STATUS_EVENT, {}).get('follow_up_status') == '2':
            why.append('status')
        if any(t in e for t in TX_EVENTS):
            why.append('txform')
        if why:
            out[s] = why
    return out


def transition_date(e):
    """Best available date of starting treatment after enrolment (or None)."""
    for evn, suf, _ in VISITS:
        d = date(e.get(evn, {}).get('transition_start_tx_time' + suf))
        if d:
            return d
    d = date(e.get(STATUS_EVENT, {}).get('tx_transfer_date'))
    if d:
        return d
    d = date(e['v1_arm_1'].get('antimac_time')) or date(e['v1_arm_1'].get('anti_mabs_initial_phase_time'))
    return d
