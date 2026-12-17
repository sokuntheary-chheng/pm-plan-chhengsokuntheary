# Schedule variance report

Version: v1.0
Date: 2026-11-20
Author: Chheng Sokuntheary

Status date: Fri 20 Nov 2026 (end of week 8, day 40)
Baseline: v1.0 (M1, Thu 8 Oct 2026), [baseline.csv](baseline.csv), not edited by this report
Sources: [baseline.csv](baseline.csv), [cpm-table.csv](cpm-table.csv), [critical-path.md](critical-path.md), [levelling-notes.md](levelling-notes.md)

**Simulated status.** A10 (open/close and timer) finished 4 working days late, A05 (auth API) finished 2 days early, and A11 (STOMP client) is 3 days behind its own plan because S3 was ill for 3 days. Variance = baseline finish minus actual or forecast finish in working days (negative = late). The forecast is a new forward pass from the status date with the actual finishes as the new ES of the successors; the baseline is left as it was.

| id | Activity | Base finish | Actual / forecast | Var (d) | Status | Cause |
|----|----------|-------------|-------------------|--------:|--------|-------|
| A05 | Auth and JWT | 2026-11-06 | 2026-11-04 actual | +2 | done | finished 2 d early (S3 took it over after levelling and had no rework) |
| A10 | Open/close, timer | 2026-11-11 | 2026-11-17 actual | -4 | done | race between a late answer and closing a question (charter risk) |
| A11 | STOMP client | 2026-11-19 | 2026-11-24 forecast | -3 | active | S3 ill for 3 d in week 8 |
| A12 | Scoring, leaderboard | 2026-11-17 | 2026-11-23 forecast | -4 | not started | starts after A10, which finished 4 d late; has 2 d float |
| A13 | Host and play pages | 2026-12-03 | 2026-12-08 forecast | -3 | not started | waits for A11 (critical) |
| A15 | History, analytics | 2026-11-24 | 2026-11-30 forecast | -4 | not started | follows A12 |
| A16 | CSV and PDF export | 2026-11-30 | 2026-12-04 forecast | -4 | not started | follows A15 |
| A17 | Toast | 2026-11-23 | 2026-11-26 forecast | -3 | not started | follows A11 (11 d float) |
| A18 | Integration tests | 2026-12-08 | 2026-12-11 forecast | -3 | not started | SS+4 after A13 |
| A21 | Deploy and runbook | 2026-12-08 | 2026-12-11 forecast | -3 | not started | FS-2 after A13 |
| A19 | Load test | 2026-12-16 | 2026-12-21 forecast | -3 | not started | after A18 and A21 |
| A23 | UML set | 2026-12-15 | 2026-12-18 forecast | -3 | not started | after A13; float 1 d is used up |
| A24 | Hand-over package | 2026-12-18 | 2026-12-23 forecast | -3 | not started | after A19, A20, A23 |
| M2 | MVP session runs end to end | 2026-12-03 | 2026-12-08 forecast | -3 | at risk | A11 slip carried through A13 |

**Net effect at the merge point.** The two slips do not add up. A10 is 4 d late, but A11 starts SS+4 after the *start* of A10 (not its finish), so only A11's own 3 d count on the critical path; the path A10, A12, A13 is now 4 d late too but A12 had 2 d of float, so at A13 it arrives 2 d late against 3 d on the A11 side. A13 therefore starts on day 42 instead of 39: **net slip of the critical path = 3 d**, not 7 d. A05's 2 d gain is irrelevant: A05 had 9 d float.

**Critical path forecast.** 63 d before the reserve (baseline 60 d): A01 A02 A03 A04 A08 A09 A10 A11 A13 A18 A21 A19 A24 (A22 follows after the reserve). Reserve: 5 d, **3 used, 2 left**. The pilot cannot start before Mon 28 Dec anyway (week 14), so the slip is absorbed by the reserve: the pilot stays on days 65 to 68 (Mon 28 Dec to Wed 30 Dec). **Pilot: holds. M2 (MVP demo): slips from Thu 03 Dec (week 10) to Tue 08 Dec (week 11)**, which needs the sponsor's written approval within 5 working days (charter section 9).

**Probability.** Remaining critical chain A13, A18 (SS+4), A19, A24 with PERT means: pre-pilot finish E = 62.5 d, sum of var = 5.03, sigma = 2.24 d. P(pilot starts on Mon 28 Dec, pre-pilot work by day 65): Z = (65 - 62.5) / 2.24 = 1.11 -> **87 %** (baseline: 91 %). P(pilot done by Fri 1 Jan, pre-pilot work by day 67): Z = (67 - 62.5) / 2.24 = 2.01 -> **98 %** (baseline: 98 %).

## Proposal (decision needed by Mon 23 Nov 2026)

The four re-planning options:

| Option | Effect | Cost | Risk |
|--------|--------|------|------|
| 1 Use the reserve | pilot unchanged; reserve 2 of 5 d left | 0 h | P(start on 28 Dec) falls to 87 % |
| 2 Fast-track | A13 starts 2 d before A11 ends (FS-2), saves 2 d | 0 h | rework if the STOMP contract changes |
| 3 Crash | S4 joins A11 for the 2 remaining days, saves 1 d | about 10 h | S4 is needed for A13 from day 39 |
| 4 Re-baseline | move M2 to week 11 and A22 stays | sponsor approval | the baseline v1.0 stays in Git; v1.1 is proposed |

**Proposal: option 1 now, plus option 4 for the MVP date only.** The PM asks the sponsor on Mon 23 Nov to accept M2 on Tue 08 Dec (week 11), keeps the pilot on 28 Dec to 30 Dec, and uses 3 of the 5 reserve days. Trigger: if the reserve left drops below 2 d at the next status date (Fri 27 Nov), option 2 is applied to A13. The baseline in baseline.csv is not changed.
