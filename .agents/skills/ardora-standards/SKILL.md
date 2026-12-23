---
name: ardora-standards
description: Locate and interpret maritime standards for ARDORA, including AIS, VDES, JANUS, BPv7 and TCPCL. Check local editions and retrieve clauses, tables and references.
---

# Resolve a requirement

Check the ARDORA archive first, then the shared INET archive and local RFC collection before seeking an external primary source. Respect offline requests. The project profile is in `doc/project/evidence/protocol/<protocol>/standards.md`. In a test-only review use the supplied scope and test evidence instead. Report edition uncertainty when the profile cannot be established.

From this skill directory, [lookup](scripts/lookup) uses the shared processor and rejects missing or stale indexes even if the processor exits successfully.

```bash
scripts/lookup list
scripts/lookup check-clauses ais A6-4.3.1.2 vdes A3-4.3.6 rr18 18
scripts/lookup vdes get clause A3-4.3.6
scripts/lookup ais5 get clause A2-3
scripts/lookup channels get clause A4
scripts/lookup rr18 get clause 18
scripts/lookup bpv7 get clause 5.6
scripts/lookup tcpcl get clause 4.1
scripts/lookup rfc791 get clause 3.2
scripts/lookup rfc1122 get clause 3.2.1.3
scripts/lookup rfc3561 get clause 10
scripts/lookup rfc3626 get clause 3.3
scripts/lookup rfc8259 get clause 4
scripts/lookup rfc9172 get clause 3
scripts/lookup rfc9173 get clause A.4
scripts/lookup rfc9713 get clause 2
scripts/lookup rfc9758 get clause 4
scripts/lookup msc593 get clause 2
scripts/lookup ais status
scripts/lookup ais get clause A6-4.3.1.2
scripts/lookup ais referenced-by figure 32
scripts/lookup janus search 'reservation interval' -n 4
scripts/lookup janus get clause D.002.08 --children --json
```

Use `check-clauses` to verify several archive pins in one processor invocation. It prints the requested node IDs in order only when every lookup succeeds. Use `get` to read the text.

Only `ais` and `janus` offer structured object and reference lookups. RFCs 791, 1122, 3561, 3626 and 8259 use numbered sections from original RFC Editor text. Count form-feed pages from one, including front matter. Rebuild with `--source "$archive/$id.txt"`. Other PDFs use searchable layout text and publisher bookmarks, except that MSC.593(111) uses the nine numbered sections of the annex. Find paragraph 2.1.3 under section 2, subparagraph .3 on PDF page 4. Use `get clause` with `--children --json` to list immediate children. Retrieve each child by its kind and label. Unbookmarked headings and tables can be embedded in the enclosing text. `rr18` covers Appendix 18 alone, physical PDF pages 332–337 of 811. A partial status is expected only for this key.

The live helper finds `ardora-standards` and `standards-tools` beside the resolved `ardora-skills` collection. Live lookups accept `ARDORA_STANDARDS_ROOT` and `ARDORA_STANDARDS_PROCESSOR`. A pinned helper uses the paths bound when the snapshot was created. Clear both overrides before checking a pin. Search unindexed PDFs too. Check the workspace’s `inet-standards` and `standards/RFC` directories for additional sources. For a stale corpus, use the processor's `build --standards-dir "$archive" --pdf "$pdf" --output "$scratch/index"` with a fresh scratch directory. Query that output directly. Keep archived evidence intact.

- **AIS.** Check M.1371-6, the channel assignments in Radio Regulations Appendix 18 and designators in M.1084-5. RFC 1662 Appendix C supplies an independent FCS calculation. Use AIS rules for frame layout. The text extract in `processed/ais` is separate from the canonical M.1371-6 index.
- **VDES.** Follow the edition referenced by each M.2092-2 clause. A3-1 names M.1371-5 Annex 7 for optional carrier sensing. A3-4.3.6 leaves the reuse edition open. Record the chosen profile. A4-4.5 specifies most significant byte first and cites M.1371-5 §3.3.7 in Annex 1. The archived edition places that section in Annex 2 (`ais5 get clause A2-3.3.7`). Distinguish Annex 3 ASM, Annex 4 terrestrial, Annex 5 satellite and Annex 6 sharing.
- **JANUS.** See the [ANEP-87 A v2 citation guide](references/janus.md). Match publication edition and packet version separately. ANEP-87 A v1 specifies packet version 3. A v2 Table I specifies 4 and Annex E retains version 3 interval formulas. Reservation index 84 means 10 s for v3 and 100.16 s for v4. Repeat index 35 means 10 s and 720 s respectively. Inspect A v2 PDF pages 16–17, 36, 39 and 107. Preserve leading zeros in Annex D. A user-class assignment alone cannot specify a cargo format.
- **DTN.** Follow RFC 9171 for bundle semantics and RFC 9174 for TCPCLv4. Separate the documented research subset from full interoperability.

Cite edition, clause or table and page convention. Check the PDF around extracted captions for continuation rows, exponents, inequality signs and footnotes. Explain which role and preconditions activate each obligation.
