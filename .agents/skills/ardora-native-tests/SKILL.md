---
name: ardora-native-tests
description: Write, run and diagnose ARDORA OMNeT++ unit, module and protocol fixtures with tests/run-test, including multi-run INI cases and debug versus release checks.
---

# Exercise a standalone fixture

Use `omnetpp-fixture-review` for run selection, timing boundaries, expected errors and release-safe assertions.

Read `tests/run-test`, the target fixture and its included test helpers. Start at the ARDORA root with OMNeT++, INET and ARDORA environments loaded in order and both libraries built in the same mode. The simulation skill's wrapper can supply the environment.

```bash
MODE=release tests/run-test tests/unit/VdesSlotClock_1.test
MODE=debug tests/run-test tests/protocol/janus/JanusScheduledService.test
```

Use the command appropriate to the built pair. The runner defaults to debug so OMNeT++ evaluates `ASSERT`, passes the mode through ARDORA_MODE and compiles each probe separately. Pass explicit paths. A failure stops subsequent files in that invocation. Preserve stdout, stderr and the exit code outside the temporary directory. The runner deletes its generated directory on exit. To inspect generated code, reproduce its generation command in a fresh directory directly under the suite to preserve relative includes and data paths.

For test inventory changes inspect `doc/project/enforcement/fixtures.py` and run `make check-project` when appropriate. The generated fixture counts describe assertion syntax. Confirm behavioral coverage in the fixture itself.
