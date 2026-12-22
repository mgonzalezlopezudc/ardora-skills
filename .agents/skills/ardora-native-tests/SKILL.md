---
name: ardora-native-tests
description: Write, run and diagnose ARDORA OMNeT++ unit, module and protocol fixtures with tests/run-test, including multi-run INI cases and debug versus release checks.
---

# Exercise a standalone fixture

When the shared `omnetpp-fixture-review` skill is available, use it for the common checks. Apply the ARDORA instructions below within the requested scope.

Read `tests/run-test`, the target fixture and its included test helpers. Start at the ARDORA root with OMNeT++, INET and ARDORA environments loaded in order and both libraries built in the same mode. The simulation skill's wrapper can supply the environment.

```bash
MODE=release tests/run-test tests/unit/VdesSlotClock_1.test
MODE=debug tests/run-test tests/protocol/janus/JanusScheduledService.test
```

Use the command appropriate to the built pair. The runner defaults to release, passes the mode through ARDORA_MODE and compiles each probe separately. Pass explicit paths. A failure stops subsequent files in that invocation. Preserve stdout, stderr and the exit code outside the temporary directory. The runner deletes its generated directory on exit. To inspect generated code, reproduce its generation command in a fresh directory directly under the suite to preserve relative includes and data paths.

- Count files, selected INI runs and executed assertions separately. Check `%extraargs`, paired iteration variables, simulation horizon, expected error diagnostics, output files and finish callbacks. A multi-case test can require a nonzero process exit. Confirm which cases supplied the errors.
- Keep operations with side effects outside ASSERT. Retain debug invariants. For a required release comparison use an unconditional check such as an explicit exception or matching external result. A successful build or print marker cannot prove a comparison ran.
- For timing checks include an observed trigger, event identity, an independently derived boundary and adjacent ticks. Start a forbidden-output watch before the first possible emission. Check callback counts at finish so zero observations cannot pass.
- For test inventory changes inspect `doc/project/enforcement/fixtures.py` and run `make check-project` when appropriate. The generated fixture counts describe assertion syntax. Confirm behavioral coverage in the fixture itself.
