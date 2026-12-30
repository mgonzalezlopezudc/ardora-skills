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

For delegated work, follow the [independent review guidance](references/independent-reviews.md). Keep the same evidence boundary across all passes. If assigned a batch, return its evidence to the coordinator.
