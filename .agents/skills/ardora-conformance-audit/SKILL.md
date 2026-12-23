---
name: ardora-conformance-audit
description: Audit ARDORA test quality, black-box assertions and missing protocol coverage across OMNeT++ .test files. Use for per-test reviews and standards gap analysis.
---

# Review what each test proves

For test-only work, stay within permitted fixtures, test helpers and standards. Do not follow imports into ARDORA implementation or use project claims that the user excluded. Apply `simulation-conformance-review` to the requirements and `omnetpp-fixture-review` to the executable checks within that boundary. State the profile assumption when only the packet version or filename identifies an edition.

Read the [classification rubric](references/classification.md) before assigning verdicts. Build a requirements inventory independently of fixture names. Classify assertion groups first, then summarize files. Keep standards relevance, effectiveness, coverage contribution and assertion availability separate.

## Fix the review scope

Confirm the checkout and resolve the target commit before dispatch. For a working-tree review identify modified and untracked inputs, including shared helpers, and give every reviewer the same snapshot. For a committed revision read its blobs or use a matching clean checkout. Do not mix a historical inventory with current fixtures.

From the checkout root, set `audit` to this skill's absolute directory and `report_csv` to the per-file report path. [inventory.py](scripts/inventory.py) reads Git trees and can compare a one-row-per-file CSV with the exact selected paths.

```bash
revision=$(git rev-parse HEAD)
python3 "$audit/scripts/inventory.py" --revision "$revision" --suite protocol/ais
# After merging the AIS reviews
python3 "$audit/scripts/inventory.py" --revision "$revision" --suite protocol/ais --check "$report_csv"
```

Omit `--suite` for all tracked `tests/**/*.test`. Repeat it for a union. Specify `--column` for another path heading. Match the report revision and selections on both sides. Check working-tree changes separately. Python cases and probes under `doc/project/evidence` belong to different inventories. A clean comparison establishes path completeness only.

## Allocate independent reviews

Only the coordinator dispatches subagents. Honor explicit instructions about model, effort, context and batch size over these defaults. If assigned a batch, return its evidence directly.

| Files | Review plan |
|---|---|
| 1–10 | Review directly. |
| 11–50 | Spawn parallel fixture reviewers with fresh contexts. |
| 51–199 | Also spawn independent standards reviewers by protocol and role. |
| 200+ | Also cross-review every batch with a different reviewer. |

Use `fork_turns="none"`. Check available models and concurrency. Prefer `gpt-6.2-sol` for fixture and standards work and `gpt-6.1-terra` for cross-review. Set `reasoning_effort="medium"` for every `gpt-6.2-sol` agent and `reasoning_effort="high"` for every `gpt-6.1-terra` agent. Keep the parent model for adjudication. If a default model is unavailable, use an available capable reviewer. Disclose substitutions. If delegation is unavailable, perform separate passes and disclose the loss of independence. Do not silently relax an explicit user requirement.

* Group 5–10 related fixtures by shared helper and scenario. Give complex fixtures their own assignment. Track exact paths, assigned role, returned evidence and outstanding work. Reuse slots in waves. Never count dispatch as completion.
* When using an uncalibrated model pair, first give both models the same small, mixed sample independently. Compare clause accuracy, source traces, counterexamples and missed cases against your own checks. Count the sample once. Adjust assignments if either model misses material evidence.
* Give standards reviewers only the requested protocol scope, roles, editions and permitted primary sources initially. Have them return a clause-by-clause list of triggers, obligations, recommendations, alternatives and observable outcomes **before** showing fixture names or findings. Then map that list to the combined evidence across suites.
* Give cross-reviewers the original inputs first. Obtain their own verdicts, then supply the first review to challenge missed violations and false alarms. Do not use a model vote to resolve disagreement.

Each fresh-context assignment must restate the checkout, snapshot, exact scope, allowed sources, forbidden implementation and prior reports, applicable skill paths including the classification rubric, requested evidence and execution limits. Use read-only reviewers that return findings to the coordinator. Do not let workers edit a shared report or delegate further.

## Return and reconcile evidence

For each assigned fixture return its repository path and separate claims by assertion group. Include the edition and clause or model contract, role, stimulus, observation, comparison and failure path with file and line references. Distinguish debug and release, explicit run selectors and actual executions. Identify a violating execution that could pass and a permitted one that could fail where plausible. Give a discriminating missing case or explain what already rules it out. Check whether the fixture permits each proposed counterexample. Label assumptions about unobserved timing or losses as conditional. A standard allowing a behavior does not establish that the configured scenario can produce it.

Reviewers return group IDs and evidence for each verdict by mode. A helper result alone cannot establish on-air behavior. Require a correlated transmission or reception for that claim. The coordinator compares groups across batches, assigns coverage contribution and maps requirements to supporting groups. Keep uncovered requirements in the inventory even when no fixture mentions them.

Record severity and confidence separately for every finding, with the consequence, evidence and proposed test. Preserve disagreements until adjudicated.

Recheck critical claims and disagreements against the primary text and executable comparisons. Preserve the difference between a necessary condition and a required immediate transition. Search neighboring suites before calling a requirement missing. Distinguish optional or out-of-profile features from absent required checks. Reassign incomplete paths. Merge one row per selected file, preserving mixed findings, and run the inventory check against the pinned selection. Reconcile working-tree additions and deletions separately. Report outstanding gaps, review independence and actual execution scope.
