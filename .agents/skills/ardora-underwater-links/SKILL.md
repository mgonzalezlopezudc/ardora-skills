---
name: ardora-underwater-links
description: Validate ARDORA acoustic and optical propagation, imported channels, modem timing, JANUS sensing, packet error models and underwater link budgets.
---

# Reconstruct the receiver's view

Use `doc/project/domain/underwater-communication.md` and the matching evidence under `doc/project/evidence/model/{acoustic,janus,optical}/`. For imported channels record direction, endpoint IDs, coordinate frame, source sample time, interpolation, validity horizon and missing-link policy.

Build an arrival timeline per receiver. Add the delay of each path to its own transmission start and end. A later departure can arrive first. Compare a lone packet, a zero-gain second arrival and a shifted interfering arrival as in `tests/module/ImportedAcousticOverlap_1.test`. Check the decoded identity as well as minimum signal-to-noise-and-interference ratio.

- **Power and errors.** Keep pressure reference, power units, noise spectral density, occupied bandwidth and profile packet length explicit. Compare absolute powers before taking their ratio. Count sensed energy, sensitivity rejection, eligible attempts, random draws and final deliveries separately. Re-reading one reception should not draw again. Use `doc/project/evidence/qualification.md` for the specific synthetic profiles and bounds.
- **JANUS.** Match the baseline version to the interval tables. Distinguish chip, preamble, data, optional wake-up and cargo durations. At the selected 26/4160 s chip duration, 32 + 144 chips occupy 1.1 s. Test fixed and adaptive background separately. For the 3 dB busy rule compare linear power with the estimated background times 10^0.3 at equality and adjacent representable values. Estimator weights need a model-specific basis.
- **Optical.** At fixed range rotate transmitter and receiver independently across their beam and field-of-view half angles. Separate zero gain from invalid geometry. Check direct-path attenuation with a uniform medium before considering scattering.

For release receiver comparisons run `make validation MODE=release OUTPUT="$fresh_path"` from the configured root with a new output path. Report the profile, denominator and acceptance rule for each comparison.
