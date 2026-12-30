---
name: ardora-native-tests
description: Writes and runs ARDORA OMNeT++ fixtures with tests/run-test. Diagnoses batch logs, parallel failures, multi-run selection and debug versus release checks.
---

# Exercise a standalone fixture

Use `omnetpp-fixture-review` for run selection, timing boundaries, expected errors and release-safe assertions.

Read `tests/run-test`, the target fixture and its included test helpers. Start at the ARDORA root with OMNeT++, INET and ARDORA environments loaded in order and both libraries built in the same mode. The simulation skill's wrapper can supply the environment.

```bash
MODE=release tests/run-test tests/unit/VdesSlotClock_1.test
MODE=debug tests/run-test tests/protocol/janus/JanusScheduledService.test
```

Match the installed libraries and set `MODE` explicitly when reporting results. The current runner defaults to debug, where OMNeT++ evaluates `ASSERT`. It passes the selected mode through `ARDORA_MODE`. For release claims trace each comparison to a failure that remains active in that build.

Pass explicit paths. A plain serial run stops on failure. With multiple workers, already running fixtures can finish after a failure. The scheduler stops taking new work unless `--keep-going` is set. Check the local runner for supported options and defaults. Preserve the exit code and logs outside its temporary directory. Reconcile per-file completion with the requested list before claiming coverage. A failed batch alone cannot tell you which cases ran.

The runner removes generated files on exit. To inspect them, reproduce its generation command under the suite so relative paths still resolve. Create a fresh directory with `mktemp -d` or `mkdir` without `-p` before passing it to `opp_test gen -w`. The generator requires an existing directory.

For test inventory changes inspect `doc/project/enforcement/fixtures.py` and run `make check-project` when appropriate. The generated fixture counts describe assertion syntax. Confirm behavioral coverage in the fixture itself.
