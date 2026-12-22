---
name: ardora-gateway
description: Diagnose missing maritime observations, freshness, queue admission, batching, retries and selection across ARDORA acoustic, optical, UDP, VDE and DTN bearers.
---

# Identify the first missing handoff

Read `doc/project/domain/gateways.md`. Correlate source and sequence across re-encoding. Follow generated, admitted, selected, submitted, acknowledged, handed off and uniquely received records. Keep record counts distinct from batch items, payload bytes, fragments and attempts. Reconcile retained and in-flight work at the stop time.

A reproducible control in `doc/project/guide/experiments.md` varies the final shore UDP port. With the release pair loaded, run from ARDORA root.

```bash
(
    set -e
    cd showcases/maritimegatewayvde
    results=$(mktemp -d)
    echo "$results"
    for config in ObservatoryVdeTer ObservatoryTerUnboundShorePort; do
        ardora --release -u Cmdenv -f surface-observatory.ini -c "$config" -r 0 \
            --result-dir="$results" >"$results/$config.log" 2>&1
    done
    grep -HE ' (handedOff|completedSuccess|unique|uniquePayloadBytes) ' "$results"/*.sca
)
```

Both configurations should complete three VDE transfers and three handoffs. Expect three unique records and 33 payload bytes in the bound case, zero in the unbound case. With no unique receipt the mean delivery age is undefined. For the inverse failure inspect run 6 of `tests/protocol/maritime/MarineVdeTerGateway.test` and distinguish missing reverse acknowledgements from lost forward data.

For queue changes, fill the last record slot and independently vary byte capacity by one serialized byte. Check record age immediately before and at expiry. Verify which record informed eligibility and which bytes were actually submitted. Exercise a delayed first completion, service-window edges, retries and stop/restart. Preserve the original deadline through bearer changes.
