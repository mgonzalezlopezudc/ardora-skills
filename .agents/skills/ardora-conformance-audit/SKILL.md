---
name: ardora-conformance-audit
description: Audit ARDORA test quality, black-box assertions and missing protocol coverage across OMNeT++ .test files. Use for per-test reviews and standards gap analysis.
---

# Review what each test proves

When the shared `simulation-conformance-review` skill is available, use it for the common checks. Apply the ARDORA instructions below within the requested scope.

For test-only work, stay within the permitted fixtures, test helpers and standards. Do not follow imports into ARDORA implementation or use project claims that the user excluded. Separate the source review from any requested runs. State the profile assumption when only the packet version or filename identifies an edition.

From the checkout root, set `audit` to this skill's absolute directory. [inventory.py](scripts/inventory.py) reads Git trees and can compare a one-row-per-file CSV with the exact selected paths.

```bash
python3 "$audit/scripts/inventory.py" --suite protocol/ais
python3 "$audit/scripts/inventory.py" --revision HEAD --check audit/standards/tests.csv
```

Omit `--suite` for all tracked `tests/**/*.test`. Repeat it for a union. Specify `--column` for another path heading. Match the report revision and selections on both sides. Check working-tree changes separately. Python cases and probes under `doc/project/evidence` belong to different inventories. A clean comparison establishes path completeness only.

For each assertion group, record the role, trigger, permitted alternatives, observed event and failure condition with source lines. Resolve actual `%extraargs`, INI iteration pairs, helper branches, signal filters, finish checks and post-run comparisons. A compile banner may accompany a substantial observer in a header. An unconditional success string can also conceal a disabled ASSERT or empty loop.

Try one concrete wrong behavior that would pass and one permitted behavior that would fail. Check whether a lost input could explain silence, a stale packet could satisfy the filter, a shared codec could reproduce its own error or two wrong events could preserve the total. Count duplicate configurations separately from distinct behavior.

Report direct, partial and local regression evidence separately. For research algorithms, identify the paper or model contract. Mark an unresolved oracle explicitly. For gaps, scan the applicable standard independently of filenames and cross-check neighboring suites. Separate absent tests, unclaimed capabilities and observed failures. Give each proposed test a discriminating stimulus and observable result.
