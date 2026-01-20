#!/usr/bin/env python3
"""Quick spot-check for per_case.metrics.jsonl

Usage: python tools/inspect_per_case.py [N]
Prints the number of lines and the first N cases (default 1) prettified.
"""
import json
import sys
from pathlib import Path

p = Path('evals/data/metrics/per_case.metrics.jsonl')
if not p.exists():
    raise SystemExit(f'File not found: {p}')

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1
count = 0
first = []
with p.open() as f:
    for line in f:
        if not line.strip():
            continue
        count += 1
        if len(first) < N:
            try:
                first.append(json.loads(line))
            except Exception:
                first.append(line.strip())

print('per_case lines:', count)
for i, item in enumerate(first, 1):
    print(f'\n--- case #{i} ---')
    try:
        print(json.dumps(item, indent=2))
    except Exception:
        print(item)
