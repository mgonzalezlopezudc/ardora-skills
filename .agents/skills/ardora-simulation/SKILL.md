---
name: ardora-simulation
description: Build standalone ARDORA against upstream INET, run OMNeT++ scenarios, port maritime NED configurations, and diagnose wrong libraries, feature mismatches and launch failures.
---

# Load one matched library pair

When the shared `omnetpp-run-checks` skill is available, use it for the common checks. Apply the ARDORA instructions below within the requested scope.

Check the INET pin and simulator version in ARDORA's README, then `COMPATIBILITY.md`, `Makefile` and `bin/ardora`. Compare the requested checkout with the actual library dependencies. A pin identifies source APIs. Two builds of that revision can enable different features.

From ARDORA or a scenario directory, use [with-ardora](scripts/with-ardora) by absolute path. It sources OMNeT++, INET and ARDORA in a child shell, returns to the caller's directory and executes its arguments. It defaults to `~/omnetpp` and the current Git root. INET selection uses `INET_ROOT` first, then the active repository's `inet_root` in `~/.config/worktree-tools/config.json`, then a sibling `inet`. Use `OMNETPP_ROOT` or `ARDORA_ROOT` for other installations. Use absolute paths. The helper stops before activation if `ARDORA_ROOT` points to another ARDORA checkout. Unset the variable to use the current tree. To deliberately use another tree, pass `--root /absolute/path` before the command. When switching from an INET shell, use `env -u INET_ROOT "$run" printenv INET_ROOT` to verify the registered build.

```bash
run="$(git rev-parse --show-toplevel)/.agents/skills/ardora-simulation/scripts/with-ardora"
# From the checkout root, after selecting a compatible built INET
(
    set -e
    cd tutorials/maritime
    results=$(mktemp -d)
    echo "$results"
    "$run" ardora --release -u Cmdenv -c Step1 -r 0 --result-dir="$results"
    grep -F 'buoy.app[0] packetReceived:count ' "$results"/*.sca
)
```

The supplied Step1 expects three deliveries. For other scenarios check the intended receiver, configuration, run number and units. Keep the scenario working directory for relative inputs.

- For builds, generate the INET makefiles and build the desired mode there first. From ARDORA use `"$run" make -j4 MODE=release` or the matching debug mode. The root Makefile regenerates ARDORA's makefile. Build serially across modes in one checkout.
- On Linux inspect `readelf -d src/libARDORA.so` and compare `ldd` with and without the selected INET src directory first in `LD_LIBRARY_PATH`. The launcher puts that directory first. An undefined OSG symbol can mean ARDORA was built with VisualizationOsg against another INET. Check the generated INET features and actual libraries before rebuilding. Debug uses the debug-suffixed pair.
- Use ARDORA's launcher for its NED roots and INET exclusions. Maritime NED types moved to `ardora.*`, framework types remain under `inet.*`, and existing C++ registrations retain INET namespaces. Loading the integrated maritime fork as well can register types twice.
