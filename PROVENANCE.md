# PROVENANCE

## What this proves

Provenance binds reported metrics to (a) repo commit, (b) dataset manifest hash, (c) variant config hashes. This supports integrity checking without rerunning experiments, ensuring that evaluation results are reproducible and tied to specific code and data snapshots.

Source file:

* `evals/data/metrics/metrics.provenance.json`

## Quick view (recommended)

```bash
python tools/show_provenance.py
```

## Typical reviewer path

1. Run `python tools/show_provenance.py` to view the provenance summary.
2. Confirm the `code_version` matches the current repo commit (via `git rev-parse HEAD`).
3. Confirm the `dataset.manifest_hash` using the validation script provided.
4. (Optional) Check variant config hashes by computing SHA256 of YAML files under `evals/configs/`.

## Checklist

### 1) Identify the recorded code snapshot

```bash
git rev-parse HEAD
```

Compare the result to `code_version` in the provenance file.

### 2) Validate the manifest hash (robust to relative paths)

The provenance file stores `dataset.manifest_path` as a path used during evaluation (often relative to `evals/`).

```bash
python - <<'PY'
import json, hashlib
from pathlib import Path

prov = json.load(open("evals/data/metrics/metrics.provenance.json"))
mp = Path(prov["dataset"]["manifest_path"])

# Resolve common layout: if provenance path is relative to evals/, prefix with "evals/"
if not mp.exists():
    mp = Path("evals") / mp

h = hashlib.sha256()
with mp.open("rb") as f:
    for b in iter(lambda: f.read(8192), b""):
        h.update(b)

print("manifest_path:", mp)
print("sha256:" + h.hexdigest())
print("expected:", prov["dataset"]["manifest_hash"])
PY
```

### 3) Optional: confirm variant config hashes

The provenance file includes per-variant `tokengate_config_hash` and `variant_config_hash`. If you need to audit these, compute SHA256 of the referenced YAML files under `evals/configs/` and compare.
