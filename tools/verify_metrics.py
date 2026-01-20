#!/usr/bin/env python3
"""Print a markdown table from evals/data/metrics/aggregate.metrics.json

Usage: python tools/verify_metrics.py
"""
import json
from pathlib import Path

p = Path('evals/data/metrics/aggregate.metrics.json')
if not p.exists():
    raise SystemExit(f'File not found: {p}')

with p.open() as f:
    a = json.load(f)

vars = a.get('variants', {})

cols = [
    ('n_cases', 'n_cases'),
    ('m1_updates', 'm1_update_count_mean'),
    ('m2_output_ctu', 'm2_output_ctu_mean'),
    ('m3_jaccard', 'm3_redundancy.jaccard_mean'),
    ('m4_trace_cov', 'm4_trace_coverage.mean'),
    ('m4_ci_low', 'm4_trace_coverage.ci_low'),
    ('m4_ci_high', 'm4_trace_coverage.ci_high'),
    ('m6a_mean', 'm6a.mean'),
    ('m6a_ci_low', 'm6a.ci_low'),
    ('m6a_ci_high', 'm6a.ci_high'),
]

hdr = '| Variant | ' + ' | '.join([c[0] for c in cols]) + ' |'
sep = '|---' + '|---' * (len(cols)) + '|' 
print(hdr)
print(sep)

def get_path(v, path):
    cur = v
    for k in path.split('.'):
        if not isinstance(cur, dict):
            return ''
        cur = cur.get(k)
        if cur is None:
            return ''
    return cur

for vname, v in vars.items():
    row = [vname]
    for _, path in cols:
        val = get_path(v, path)
        # format floats
        if isinstance(val, float):
            row.append(f"{val:.6f}")
        else:
            row.append(str(val))
    print('| ' + ' | '.join(row) + ' |')
