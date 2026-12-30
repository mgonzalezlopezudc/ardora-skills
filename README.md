# ARDORA skills

Use these skills with the standalone ARDORA checkout. Each directory in [.agents/skills](.agents/skills/) is a Codex skill. To use one directly, point Codex at its SKILL.md. For automatic discovery use `setup-project --ensure .` in the registered ARDORA worktree and start a fresh session. The `ardora-default` profile adds shared simulation methods without exposing INET-only skills. The source suite lives independently of the simulator and of the standards archive.

| Task | Skill |
|---|---|
| Look up a maritime clause, edition or table | [ardora-standards](.agents/skills/ardora-standards/SKILL.md) |
| Write or review standards-derived project records | [ardora-standards-evidence](.agents/skills/ardora-standards-evidence/SKILL.md) |
| Audit what an existing test proves and find coverage gaps | [ardora-conformance-audit](.agents/skills/ardora-conformance-audit/SKILL.md) |
| Build, load or troubleshoot the library pair and run a scenario | [ardora-simulation](.agents/skills/ardora-simulation/SKILL.md) |
| Author or run a native OMNeT++ fixture | [ardora-native-tests](.agents/skills/ardora-native-tests/SKILL.md) |
| Trace AIS, ASM, VDE-TER and VDE-SAT transmissions | [ardora-maritime-radio](.agents/skills/ardora-maritime-radio/SKILL.md) |
| Qualify acoustic, optical or JANUS reception | [ardora-underwater-links](.agents/skills/ardora-underwater-links/SKILL.md) |
| Diagnose observation admission, dispatch or shore delivery | [ardora-gateway](.agents/skills/ardora-gateway/SKILL.md) |
| Follow BPv7 and TCPCL transfers across contacts | [ardora-dtn](.agents/skills/ardora-dtn/SKILL.md) |
| Evaluate motion, ranging, fleet commitments and energy | [ardora-missions](.agents/skills/ardora-missions/SKILL.md) |
| Run a reproducible study and interpret its results | [ardora-experiments](.agents/skills/ardora-experiments/SKILL.md) |

## Helpers

Run the following from the ARDORA checkout. The live standards helper resolves the `standards-tools` and `ardora-standards` directories beside this collection, including when launched through a worktree link. The simulation wrapper needs a compatible INET build. The `# ARDORA_ACTIVATES_FRAMEWORKS` marker in `setenv` tells the launcher that the checkout selects, validates and activates both frameworks. Earlier self-activating checkouts are recognized by their use of the `OMNETPP_ROOT` default. An activation failure stops the command without retrying the legacy setup. Explicit `OMNETPP_ROOT` and `INET_ROOT` take precedence. For older checkouts that require both frameworks to be loaded first, the wrapper still uses the registered INET build or a sibling `inet` when `INET_ROOT` is unset. Clear a conflicting `ARDORA_ROOT` before changing worktrees or pass `--root PATH` before the command to select another tree deliberately. Pinned lookups keep the snapshot’s processor and archive paths.

```bash
skills="$(git rev-parse --show-toplevel)/.agents/skills"
"$skills/ardora-standards/scripts/lookup" janus get clause 2.2.2
python3 "$skills/ardora-conformance-audit/scripts/inventory.py" --suite protocol/ais
MODE=release "$skills/ardora-simulation/scripts/with-ardora" tests/run-test tests/unit/VdesSlotClock_1.test
```

Run `python3 -m unittest discover -s tests` from the suite root for isolated helper checks. These use temporary files, Git and stub environments. They do not execute simulations.

The [GitHub Actions workflow](.github/workflows/validate.yml) also checks the declared skills, dependencies and resources through the installer using pinned sibling revisions. Update its `ref` entries when adopting companion changes.
