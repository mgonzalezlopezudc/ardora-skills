---
name: ardora-dtn
description: Trace ARDORA BPv7 and TCPCLv4 delivery, contact routing, duplicate suppression, fragmentation, retained copies, expiry and status reports.
---

# Follow one bundle across contacts

Start with `doc/project/domain/delay-tolerant-networking.md`. Protocol records are in `doc/project/evidence/protocol/bpv7`, model records in `doc/project/evidence/model/dtn`, and the ordinary fixtures in `tests/protocol/dtn`. Research probes in the evidence tree may describe earlier integrated revisions. Verify the selected profile before interpreting a rejection as a defect.

Carry the original observation source, sequence and generation time through admission. Correlate BP source, creation time, sequence and fragment extent separately from TCPCL session, transfer ID and cumulative acknowledgement length. A retransmission through a new relay can change forwarding metadata while retaining the same bundle identity.

- In `MarineDtnGateway.test`, generation at 1 s with deadline 4.5 s leaves 2.4 s at the 2.1 s offer. Check just before and at the exclusive observation deadline. Apply BP lifetime and Bundle Age separately, including zero creation timestamps and residence time.
- For contact closing or restart, record which store, queue or convergence layer still owns bytes and which event releases them. Distinguish an acknowledgement arriving after final submission from fresh transmission after expiry. Follow a stale ACK across a new session and check its effect on the new transfer.
- For fragments, drive out-of-order overlap, competing identities and missing extents. Verify exact reconstructed bytes and delivery count. For reports, match subject, fragment extent, status, reason, time and reverse contact, with reporting disabled as a control.
- Treat a scripted peer on both ends as framing evidence when only the framer is under test. Exercise an actual endpoint to claim negotiation behavior. Distinguish transport acceptance, local application registration and final consumption.

For BPv7 encoding compare literal external bytes and independent CRCs. An indefinite-length CBOR block array and an indefinite-length block data byte string have different status under RFC 9171 §§4.1 and 4.3.2. Record any narrower profile separately.
