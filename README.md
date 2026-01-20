# EXAIM

This repository is the research artifact for EXAIM (Explainable AI Middleware): a middleware layer that converts streaming, interleaved multi-agent reasoning traces into concise, schema-constrained clinical summaries (SBAR/SOAP-aligned). The repo includes the EXAIM implementation, demo integration, and a reproducible evaluation package with committed artifacts (traces, runs, calibration outputs, and computed metrics).

Note: some evaluation artifacts retain the legacy `exaid.*` namespace for backwards-compatible reproducibility.

## Claims Boundary

This repository evaluates EXAIM as a research prototype for explainable AI middleware in clinical summarization. We explicitly do not claim:

- Diagnostic correctness, clinical safety, or patient outcomes
- Clinician workload reduction or usability improvements
- Generalizability beyond the evaluated synthetic scenarios
- Production readiness or regulatory compliance

We report proxy metrics: output volume, redundancy, coverage, faithfulness proxies, and computational overhead.

## Installation

### Option A — Minimal (recommended for quick metric checks)

If you only want to inspect the committed evaluation artifacts, you only need Python.

* Python 3.10+ recommended.

```bash
python tools/verify_metrics.py
python tools/show_provenance.py
```

### Option B — Full Python environment (for running demos / code)

```bash
python -m venv .venv
# Windows:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### Option C — Docker (for evaluation reruns / calibration)

Prereq: Docker + Docker Compose.

## Usage

### Minimal Reproduction Path

```bash
python tools/verify_metrics.py
python tools/show_provenance.py
# (optional) docker compose -f docker-compose.evals.yml run --rm evals scripts/validate.sh
# (optional) docker compose -f docker-compose.evals.yml run --rm evals scripts/compute_metrics.sh
```

### 1) Inspect committed evaluation artifacts (no API keys)

From repo root:

```bash
python tools/verify_metrics.py
python tools/show_provenance.py
python tools/inspect_per_case.py 1
```

What these do:

* `verify_metrics.py` prints a compact Markdown table from `evals/data/metrics/aggregate.metrics.json`.
* `show_provenance.py` prints `evals/data/metrics/metrics.provenance.json`.
* `inspect_per_case.py` prints a small spot-check from `evals/data/metrics/per_case.metrics.jsonl`.

### 2) Optional: rerun evaluation steps in Docker

From repo root:

```bash
docker compose -f docker-compose.evals.yml build
docker compose -f docker-compose.evals.yml run --rm evals scripts/validate.sh
docker compose -f docker-compose.evals.yml run --rm evals scripts/compute_metrics.sh
```

Additional commands:

```bash
docker compose -f docker-compose.evals.yml run --rm evals scripts/calibrate_tokengate.sh
docker compose -f docker-compose.evals.yml run --rm evals scripts/run_variants.sh
```

Notes:

* Building the eval image downloads scispaCy assets and UMLS linker resources (large; expect multi-GB download). Reported paper numbers are computed from committed artifacts in evals/data/metrics/; reruns requiring UMLS are optional and may require local licensing/setup.
* Trace generation (`scripts/make_traces.sh`) requires an OpenAI API key; it is not required if you use committed traces.

### 3) Optional: run the demo UI (not required for evaluation)

```powershell
.\start-dev.ps1
```

## Repository structure (high-level)

* `exaim_core/` — EXAIM implementation (TokenGate, BufferAgent, SummarizerAgent, orchestrator)
* `infra/` — model/provider registry and shared infrastructure
* `demos/` — backend + demo applications (not used in evaluation)
* `demos/frontend/` — Next.js demo UI
* `evals/` — evaluation harness (configs, schemas, CLI, scripts)
* `evals/data/` — committed evaluation artifacts (traces, runs, calibration, metrics)
* `tools/` — small helpers (print metrics, provenance, per-case spot checks)

## Documentation

* `REPRODUCE.md` — evaluation workflows (Python + Docker)
* `ARTIFACT_MAP.md` — one-page directory map
* `PROVENANCE.md` — provenance checklist and integrity checks
