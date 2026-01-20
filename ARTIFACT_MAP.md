# ARTIFACT_MAP

A one-page map of the repository.

## Core implementation

* `exaim_core/` — EXAIM middleware (TokenGate, BufferAgent, SummarizerAgent, orchestrator)
* `infra/` — provider registry / shared infra
* `exaid_core/` — shared utilities and legacy naming used by evaluation artifacts (Legacy naming retained for evaluation artifact paths and schema IDs; main system is exaim_core/.)

## Demos

* `demos/` — backend demos and integration examples
* `demos/frontend/` — Next.js UI (optional)

## Evaluation harness

* `evals/cli/` — CLI entrypoints (run variants, compute metrics, validate artifacts, etc.)
* `evals/configs/` — experiment configuration YAMLs
* `evals/schemas/` — JSON schemas for traces/runs/metrics/provenance
* `evals/scripts/` — convenience scripts used by Docker workflows
* `evals/src/` — metric computation and evaluation logic

## Committed evaluation artifacts

* `evals/data/traces/` — trace logs (timed stream deltas)
* `evals/data/manifests/` — dataset manifests and case lists
* `evals/data/runs/` — variant run outputs
* `evals/data/calibration*/` — TokenGate calibration outputs
* `evals/data/metrics/` — computed metrics artifacts (aggregate + per-case + provenance)

These are committed to support zero-key reproduction of reported metrics.

## Helper scripts

* `tools/verify_metrics.py` — print a compact Markdown table from aggregate metrics
* `tools/show_provenance.py` — print provenance JSON
* `tools/inspect_per_case.py` — spot-check per-case metrics records
