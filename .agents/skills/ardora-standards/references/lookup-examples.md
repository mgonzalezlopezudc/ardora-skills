# Local standards lookup examples

Run these commands from the skill directory. The aliases select the indexed editions in the local archive. Check the returned document ID before citing a result.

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
