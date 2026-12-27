---
name: ardora-conformance-audit
description: Audit ARDORA test quality, black-box assertions and missing protocol coverage across OMNeT++ .test files. Use for per-test reviews and standards gap analysis.
---

# Review what each test proves

For test-only work, stay within permitted fixtures, test helpers and standards. Do not follow imports into ARDORA implementation or use project claims that the user excluded. Apply `simulation-conformance-review` to the requirements and `omnetpp-fixture-review` to the executable checks within that boundary. State the profile assumption when only the packet version or filename identifies an edition.

From the checkout root, set `audit` to this skill's absolute directory. [inventory.py](scripts/inventory.py) reads Git trees and can compare a one-row-per-file CSV with the exact selected paths.

```bash
python3 "$audit/scripts/inventory.py" --suite protocol/ais
python3 "$audit/scripts/inventory.py" --revision HEAD --check audit/standards/tests.csv
```

Omit `--suite` for all tracked `tests/**/*.test`. Repeat it for a union. Specify `--column` for another path heading. Match the report revision and selections on both sides. Check working-tree changes separately. Python cases and probes under `doc/project/evidence` belong to different inventories. A clean comparison establishes path completeness only.

Count duplicate configurations separately from distinct behavior. Report direct, partial and local regression evidence separately. For research algorithms, identify the paper or model contract. Mark an unresolved oracle explicitly.

## Allocate independent reviews

Before delegating, use the global `agent-orchestration` skill for dispatch, independent contexts, budget checks, retries and reconciliation. Honor explicit instructions about model, effort, context and batch size over these defaults. If assigned a batch, return its evidence directly.

For standalone audits without the coordinator skill, verify any spending limit before scaling beyond a pilot.

Use `fork_turns="none"`. Check available models and concurrency. Use the newest available Sol at medium effort for fixture and standards work, and Terra at high effort for cross-review. Resolve versions through `agent-orchestration` and record the selected IDs and efforts. Keep the parent model for adjudication. If a default model is unavailable, use an available capable reviewer. Disclose substitutions. If delegation is unavailable, perform separate passes and disclose the loss of independence. Do not silently relax an explicit user requirement.
