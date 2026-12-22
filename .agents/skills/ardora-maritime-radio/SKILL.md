---
name: ardora-maritime-radio
description: Investigate ARDORA AIS and VDES slot selection, shared transmitter arbitration, ASM reservations, terrestrial or satellite data exchange and radio timing.
---

# Trace a specific transmission

Use `doc/project/domain/maritime-radio.md` and the relevant AIS or VDES evidence profile for the modeled boundary. Check the applicable standard when deciding required behavior. For a test-only request stay with the tests and permitted standards.

Track a row per station, channel, frame, slot and message or session. Record what this station decoded, the candidates it derived, the proposed reservation, shared-equipment decision, actual radio start/end, independent peer reception and application outcome. A denied grant and a decoding failure affect different counts.

- Reconstruct AIS slot boundaries from the epoch and absolute index using 2,250 slots per minute. Round at the simulation resolution only after calculating each boundary. Check the adjacent ticks and minute rollover against `tests/unit/VdesSlotClock_1.test`. Use the applicable VDE slot map and link ID for data capacity.
- For reuse, verify the occupied slot actually selected and transmitted, with a near or ineligible control. See `M13716AisIntentionalMobileSlotReuse.test`. To test visibility, lose the announcement at only one receiver and compare the candidate sets.
- For ASM, separate external allocations on a channel from all-channel unavailability. Check who is addressed, same-equipment reservations, own reception and protected AIS commitments before inferring priority.
- For VDE, correlate active bulletin, grant, direction, link mode, bytes per fragment, acknowledgement window and retry bitmap. Change one leg or lose one control message. Verify no expired grant is reused after restart. Inspect the selected scenario and variant in shared VDES headers before counting independent cases.
- Compare position workloads per ship alongside VDE successes when testing coexistence. Packet-level timing and interference results support only the modeled PHY behavior.
