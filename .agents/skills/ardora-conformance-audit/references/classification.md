# Classifying black-box evidence

## Assertion groups

An assertion group tests one observable claim under the same preconditions and failure mechanism. Split when the role, expected outcome or verdict changes, even inside one callback. Include claimed behavior with no comparison. Separate generation, reception and delivery if they can fail independently.

Give each group a stable ID within the audit. Record its repository path, scenario or run, claim, requirement IDs or model reference, evidence lines and the four dimensions below. Give separate effectiveness verdicts for debug and release when they differ. State the reason for each judgment.

### Standards relevance

| Label | Basis for the claim |
|---|---|
| Normative | A mandatory rule or prohibition applies to this role under the stated conditions. |
| Recommended | The standard recommends the behavior. Record permitted departures. |
| Optional | The claim concerns whether a permitted capability is offered. |
| Profile-specific | A chosen profile or configuration selects among permitted alternatives. Identify that choice. |
| Local regression | The expected behavior comes from a local API, integration or harness contract. |
| Research model | A paper or stated model contract supplies the expectation. Cite it. |
| Unresolved | The governing edition, applicability or expected behavior cannot be established. |

An optional feature can impose mandatory behavior once enabled. Classify that behavior as Normative and record the enabling condition. Split a local exact-value check from a standard's permitted range.

### Effectiveness

| Label | Decision for this claim and mode |
|---|---|
| Effective | The stimulus reaches the relevant condition and an enforceable comparison distinguishes the claimed result from plausible violations. |
| Partial | The check observes the claimed outcome directly but misses a material violation within the claim. Give a passing counterexample. |
| Indirect | Only a proxy is checked, such as a selected slot instead of an actual transmission. |
| Ineffective | There is no meaningful failure path for the claim, for example an unconditional success marker after a disabled check. |
| Incorrect | The expected result conflicts with the applicable rule. Cite the conflicting text. |
| Overrestrictive | The expected result is legal but excludes other permitted outcomes without a justified profile constraint. |
| Inconclusive | Evidence is insufficient to determine what the check establishes. Identify the missing evidence. |

Before assigning Incorrect or Overrestrictive, check interacting rules for the same role and phase, including startup, access restrictions, exceptions and negotiated options. Cite a conflicting rule or a concrete permitted alternative that survives those constraints. An upper deadline alone does not establish that an earlier transmission is permitted. If the interpretation remains uncertain, use Inconclusive and record the open question.

Assess the correctness of the expectation even if a build omits it. Preserve an incorrect or overrestrictive expectation as a finding alongside any disabled-mode verdict. A narrow, well-tested claim can be Effective while its broader requirement remains partially covered.

### Coverage contribution

Compare groups addressing the same requirement across the selection, separately for each build mode. Credit only the properties each group establishes. The coordinator decides this after merging batches. Reviewers supply candidate matches. Cite peer group IDs for every non-unique contribution.

| Label | Incremental evidence |
|---|---|
| Unique | No other group covers this claim. |
| Complementary | Another group addresses the same requirement under different conditions, roles or boundaries. |
| Overlapping | Some cases repeat, but an independent observation or comparison adds evidence for those cases. |
| Redundant | Removing this group loses no evidence. Identify the retained equivalent or superset. |

Retain one representative of equivalent groups. Never mark all copies removable. A repeated configuration with a different observation can add evidence. Leave contribution unassigned with a reason when no usable evidence exists or comparison is incomplete. Do not equate an untested claim with unique coverage.

### Assertion availability

Use **Debug and release**, **Debug only**, **Release only**, **Mixed**, **Neither** or **Unverified**. Mixed means some relevant checks survive and others disappear. Identify which. Neither requires evidence that neither mode enforces the claim. Unverified means the mode or failure path is unknown. A marker alone does not count. Keep evaluation of the test code separate from which runs actually executed. A deliberately debug-only invariant is a finding only if it leaves a gap in the requested coverage. Check for operations outside assertions that still run with missing observations, such as accessing the first element after a disabled size check. A crash does not establish a correct comparison.

## Requirements inventory

Derive requirements before mapping tests, including for small reviews. Give each independently testable obligation or recommendation an ID, edition and clause, role, trigger, profile conditions, permitted alternatives and expected observable result. Map it to zero or more group IDs. Record coverage per mode within the declared scope.

| Status | Evidence across the selection |
|---|---|
| Covered | Direct checks collectively establish the scoped requirement and its material conditions. |
| Partially covered | Some direct evidence exists, with specific roles, conditions or boundaries still open. |
| Covered only indirectly | Only proxy observations support the requirement. |
| Uncovered | An applicable requirement has no supporting check after searching the selection. |
| Incorrectly tested | The available comparisons enforce an incorrect or unjustifiably narrow rule without a sound check of the requirement. |
| Outside the selected profile | An identified role or enabling condition is explicitly excluded. Cite the scope decision. |
| Unresolved | Applicability or evidence remains uncertain. State what would resolve it. |

If sound and flawed checks coexist, assess coverage from the sound evidence and preserve each defect separately. Never count duplicates, local regressions or model checks as additional standards obligations. Report counts by status and mode. State the denominator and keep unresolved and excluded requirements visible. A sample cannot establish project-wide absence.

## Findings and file summaries

Give each finding an ID, affected group or requirement IDs, a concrete consequence, supporting evidence, a proposed correction and two independent judgments with reasons. For a coverage gap, specify a discriminating test.

* **Severity** measures impact on the audit decision. High means a material violation can go undetected or compliant behavior can be rejected on an important path. Medium means a bounded scenario or secondary condition is misclassified or missed. Low means limited impact such as duplicate maintenance cost.
* **Confidence** measures support for the finding. High means the governing rule and failure path are clear from primary evidence or a controlled demonstration. Medium means an identified assumption remains. Low means a plausible concern needs further evidence. Keep low-confidence concerns provisional.

Summarize each file once with the column `Repository path`, group IDs, their dimension values by mode, requirement IDs and finding IDs. Preserve the mapping from group to verdict. Do not average verdicts or replace them with a single worst grade. Keep separate totals for files, groups, requirements and findings. Reconcile all IDs in both directions, including requirements with no group and local groups with no standards reference.

### Example of a mixed result

Suppose a rule requires a response by a deadline with the triggering request ID. Group G1 throws if the only response is late or missing. G2 checks its ID with a debug-only assertion. Assume no other evidence in scope.

| Group | Relevance | Effectiveness in debug | Effectiveness in release | Contribution | Availability |
|---|---|---|---|---|---|
| G1 timing | Normative | Effective | Effective | Unique for timing | Debug and release |
| G2 identity | Normative | Effective | Ineffective | Unique in debug, none in release | Debug only |

The file has Mixed availability. The combined requirement is Covered in debug and Partially covered in release. A timely reply with the wrong ID passes release. If release qualification is required, record a finding with severity based on the consequences of accepting an unrelated reply and confidence based on the verified build flags and failure path.
