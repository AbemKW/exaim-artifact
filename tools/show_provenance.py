#!/usr/bin/env python3
"""Pretty-print the provenance JSON and echo the recorded code_version.

Usage: python tools/show_provenance.py
"""
import json
from pathlib import Path
import sys

p = Path('evals/data/metrics/metrics.provenance.json')
if not p.exists():
    raise SystemExit(f'File not found: {p}')

with p.open() as f:
    prov = json.load(f)

print('PROVENANCE (pretty):')
print(json.dumps(prov, indent=2))

code_version = prov.get('code_version')
if code_version:
    print('\nRecorded code_version:', code_version)
    print('To compare with the current working tree run: git rev-parse HEAD')
else:
    print('\nNo code_version field found in provenance file.')
