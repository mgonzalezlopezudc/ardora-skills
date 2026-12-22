---
name: ardora-missions
description: Evaluate ARDORA maritime mobility, AUV ranging and navigation, cooperative mission decisions, propulsion energy, fleet recovery and docking studies.
---

# Reconstruct the state available at each decision

Use `doc/project/domain/mobility-and-geography.md` and `doc/project/domain/autonomy-and-energy.md`. For worked studies see `showcases/underwaterranging/FUSION.md`, `WAYPOINT-NAVIGATION.md` there and `showcases/maritimecooperation/FLEET-AUTONOMY.md`.

- Preserve frame, vertical datum, axis signs, epoch, interpolation and antenna offset. Depth 150 m maps to local height −150 m only with an upward axis and zero surface. Rotate at fixed hull position to isolate offset motion. Sample both sides of each waypoint, before the first sample, after the final sample and following a rejected segment update.
- Track transmit and receive instants, endpoint clock offsets, turnaround time and estimate publication. Separate ground truth used for scoring from estimates available to the controller. Delay an estimate past a decision and compare the selected next hop or waypoint. Retain missing and rejected fixes in the denominator where appropriate.
- For cooperation, compare task and vehicle identities and lease ownership. Matching assignment counts can conceal duplicate commitments. Lose one bidding round and delay one bid across the decision boundary. Check recovery and late-message handling separately.
- Reconcile stored joules at equal mission horizons with generation, propulsion, radio, sensing, docking and losses to capacity limits. Account for depletion and time spent shut down. Pair energy with completion, return time and residual tasks so an early failure cannot appear more efficient solely by stopping sooner.
