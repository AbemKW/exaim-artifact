# REPRODUCE

This document provides common ways to run the artifact. The fastest workflow is to inspect the committed evaluation outputs. Docker is provided for controlled reruns (calibration, variant runs, metric recomputation).

## Prerequisites

* Minimal workflows: Python 3.10+
* Docker workflows: Docker + Docker Compose

## A) Inspect committed metrics (fast path)

From repo root:

```bash
python tools/verify_metrics.py
```

Key files:

* `evals/data/metrics/aggregate.metrics.json` — aggregate metrics per variant (means + intervals)
* `evals/data/metrics/per_case.metrics.jsonl` — per-case metric records (optional)
* `evals/data/metrics/metrics.provenance.json` — provenance (commit, dataset identifiers, config hashes)

Provenance summary:

```bash
python tools/show_provenance.py
```

Optional per-case spot-check:

```bash
python tools/inspect_per_case.py 1
```

## B) Docker evaluation environment (controlled reruns)

### Prerequisites

- Docker and Docker Compose installed
- No host Python required (evaluation runs in container)

### MAC Submodule

EXAIM uses a forked MAC repository with delta/chunk-level streaming instrumentation:

- Fork URL: https://github.com/AbemKW/mac-streaming-traces
- Path: `third_party/mac`
- Purpose: Capture per-delta emission timestamps (`t_emitted_ms`) for realistic streaming replay

**Invariant:** This fork only adds transparent delta/chunk-level timing instrumentation. All MAC conversation logic, agent orchestration, speaker selection, and termination conditions remain unchanged from the original implementation.

The submodule is pinned to a specific commit for reproducibility. Initialize with:

```bash
git submodule update --init --recursive
```

**Important:** If the MAC submodule commit is updated, traces MUST be regenerated before running any evaluation. Results obtained from mismatched traces and submodule commits are invalid. This constraint is enforced to preserve trace–code provenance; provenance hashes in metrics.provenance.json allow detecting mismatches.

---
### Build

```bash
docker compose -f docker-compose.evals.yml build
```

Note: this image downloads scispaCy models and UMLS linker resources (large; multi-GB).

### Validate artifacts against schemas

```bash
docker compose -f docker-compose.evals.yml run --rm evals scripts/validate.sh
```

#### Expected outputs

- Produces "no output" on success or "schema OK" messages.
- Logs written to evals/data/logs/ (if any validation errors occur).

### Run variants (produces `evals/data/runs/`)

```bash
docker compose -f docker-compose.evals.yml run --rm evals scripts/run_variants.sh
# or a single variant:
docker compose -f docker-compose.evals.yml run --rm evals scripts/run_variants.sh V3
```

#### Expected outputs

- Writes run artifacts to evals/data/runs/.

### Compute metrics (writes to `evals/data/metrics/`)

```bash
docker compose -f docker-compose.evals.yml run --rm evals scripts/compute_metrics.sh
# or for one variant:
docker compose -f docker-compose.evals.yml run --rm evals scripts/compute_metrics.sh V3
```

#### Expected outputs

- Writes metrics to evals/data/metrics/.

### TokenGate calibration (writes to `evals/data/calibration*/`)

```bash
docker compose -f docker-compose.evals.yml run --rm evals scripts/calibrate_tokengate.sh
```

#### Expected outputs

- Writes calibration outputs to evals/data/calibration*/.

### Trace generation (optional; requires API key)

Trace generation uses MAC as an upstream trace generator and requires an OpenAI API key.

```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="your_key_here"
# macOS/Linux
export OPENAI_API_KEY="your_key_here"

docker compose -f docker-compose.evals.yml run --rm evals scripts/make_traces.sh
```

## C) Demo UI (optional)

The demo UI is not required for evaluation reruns. To start the demo backend + frontend locally:

```powershell
.\start-dev.ps1
```
