---
name: ardora-standards-evidence
description: Derive ARDORA protocol checks from standards and maintain doc/project catalogs, feature maps, coverage ledgers and conformance claims.
---

# Connect requirements to evidence

Read `doc/project/guide/derive-tests.md` and the selected protocol's source record. Use the local standards archive for normative text. The longer INET method lives in `doc/project/guide/derive-tests-from-a-standard.md` in the INET checkout. Treat its depth levels as an optional assessment framework unless ARDORA adopts them.

Under `doc/project/evidence/`, keep each statement in the right place.

| Location | Content |
|---|---|
| `protocol/<name>/standards.md` | Governing edition, normative dependencies, profiles and superseded clauses |
| `standard/<edition>/catalog.md` | Stable IDs, source locator, role, trigger, required or permitted behavior and exceptions |
| `protocol/<name>/features.md` | Group IDs by capability and applicability |
| `protocol/<name>/checks.md` | Independent peer scenario, arithmetic, controls and ordered observations |
| `model/<name>/coverage.md` | Statement, feature, check, exact fixture and run, status, verdict and evidence link |
| Model results and conformance records | Revision, configuration, limitations and the claims justified by observations |

Reuse existing identifiers. BPv7 evidence spans `protocol/bpv7` and `model/dtn`. VDES has release-specific verification reports. Distinguish extraction-era INET evidence from standalone results by revision. Preserve a new edition alongside the historical catalog when field meanings change.

Check both directions. Every claimed behavior should resolve to a discriminating check or explicit verification debt. Every coverage verdict should resolve to a fixture, case, run and source requirement or named model choice. A feature absent from the ledger remains unresolved even if a related research probe exists. Check for catalog omissions against the full applicable clauses, including prohibitions.

For an INET-style assessment, separate target from achieved depth (survey, core, edge, dynamics, complete). Record applicability, test availability, execution and verdict independently. A failed check still examined a behavior. Keep the tolerance and its independent derivation with the check. Follow `guide/change-a-baseline.md` for reference changes. For document changes use `make check-project` when in scope. For archive-backed inventory or catalog changes use `make check-standards`, which includes the project checks and reconciles the inventory against the local archive. If the archive is unavailable, report the missing check. Verify the semantic mapping separately.
