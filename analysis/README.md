# NTMPD-TAIWAN analysis scripts

Scripts only. **Never commit REDCap exports or any file with patient codes.**
Run each with the data export (and dictionary where needed) as arguments:

```
python3 -I analysis/transition_reasons.py <data.csv> <dictionary.csv>
python3 -I analysis/obs_followup_gap.py <data.csv> [cutoff YYYY-MM-DD]
```

- `ntm_common.py` – loader, site codes, species, observation→treatment detection, transition date.
- `transition_reasons.py` – counts of transitioned patients, recorded reasons, sites, species, days to transition.
- `obs_followup_gap.py` – observation patients without a 6-month visit: not yet due vs. overdue.
- `aspergillus_igg.py` – A. fumigatus / A. niger IgG high (>=40) vs low: baseline features, 6-month conversion, overlap.
- `stats.py` – Mann-Whitney U, Fisher exact, median (IQR).
