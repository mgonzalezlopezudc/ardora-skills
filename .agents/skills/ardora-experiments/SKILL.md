---
name: ardora-experiments
description: Design and run ARDORA maritime research campaigns, paired comparisons, sensitivity studies and reproducible result validation using tests/maritime.
---

# Choose the evidence route

Use the active checkout's `tests/maritime/README.md` and `tests/maritime/research.md`. From the configured checkout root, select the smallest relevant route.

| Question | Entry point |
|---|---|
| Which scenarios and prerequisites exist? | `python3 tests/maritime/research.py catalogue` |
| Do tutorial and multi-hop controls hold? | `python3 tests/maritime/maritime.py tutorial integration` |
| How do factors interact? | `python3 tests/maritime/research.py sensitivity "$work/sensitivity"` |
| Which external comparisons are valid? | `python3 tests/maritime/research.py compare --help` and the common workload descriptor |
| Which claims have evidence? | `python3 tests/maritime/research.py dashboard "$work/maturity.html"` and `plan/pending/maritime-inventory.md` |

Use a fresh `work=$(mktemp -d)` and distinct output children. Check VisualizationOsg dependencies for full tutorials and study-specific Python requirements. Direct runs record library identities in `environment.json` and completion in `runs.json`. Extension studies may keep separate logs. Verify expected runs against completed records and retained scalars or vectors before pooling.

Define the metric, denominator, horizon and exclusions first. For stochastic comparisons verify identical offered inputs and stream assignments within a pair. Compute one metric per run and one difference per independent pair. For precision stopping inspect planned looks, bounds, achieved half-width and budget exhaustion. Reusing an ordinary fixed-sample interval at repeated looks changes its coverage.

For external models match geometry, event times, packet sizes, link delay and inclusion rules. SimPy's direct-path check covers that workload only. Separate fixed controls, model calibration, validation on independent data and measured deployment claims. Preserve failed controls alongside the successful cases. For long studies update a report as results arrive.
