# Critical path · Realtime Quiz schedule

Version: v1.0
Date: 2026-10-08
Author: Chheng Sokuntheary

Sources: [cpm-table.csv](cpm-table.csv), [network.md](network.md), [estimates.csv](estimates.csv). Day 0 is the start of Mon 28 Sep 2026; durations are the PERT durations of Task 2; the 5 d of A22 (FS+5) is the visible schedule reserve.

The network has 17 paths from Start to End.  The table lists every one of them, longest first.

| Path (Start ... End) | Length | Note |
|---|---:|---|
| A01-A02-A03-A04-A08-A09-A10-A11-A13-A18-A19-A24-A22 | 68 d | critical |
| A01-A02-A03-A04-A08-A09-A10-A11-A13-A21-A19-A24-A22 | 68 d | critical |
| A01-A02-A03-A04-A08-A09-A10-A11-A13-A23-A24-A22 | 67 d | near-critical |
| A01-A02-A03-A04-A08-A09-A10-A12-A13-A18-A19-A24-A22 | 66 d | near-critical |
| A01-A02-A03-A04-A08-A09-A10-A12-A13-A21-A19-A24-A22 | 66 d | near-critical |
| A01-A02-A03-A04-A08-A09-A10-A12-A13-A23-A24-A22 | 65 d | near-critical |
| A01-A02-A03-A04-A08-A09-A10-A11-A13-A18-A20-A24-A22 | 62 d |  |
| A01-A02-A03-A04-A08-A09-A10-A12-A15-A16-A19-A24-A22 | 62 d |  |
| A01-A02-A03-A04-A08-A09-A10-A12-A13-A18-A20-A24-A22 | 60 d |  |
| A01-A02-A03-A04-A05-A13-A18-A19-A24-A22 | 58 d |  |
| A01-A02-A03-A04-A05-A13-A21-A19-A24-A22 | 58 d |  |
| A01-A02-A03-A04-A05-A13-A23-A24-A22 | 57 d |  |
| A01-A02-A03-A04-A08-A09-A10-A11-A17-A19-A24-A22 | 57 d |  |
| A01-A02-A03-A04-A05-A13-A18-A20-A24-A22 | 52 d |  |
| A01-A02-A03-A04-A05-A14-A19-A24-A22 | 48 d |  |
| A01-A02-A03-A04-A08-A09-A14-A19-A24-A22 | 45 d |  |
| A01-A02-A03-A04-A06-A07-A19-A24-A22 | 43 d |  |

**Project duration: 68 working days** (pilot on days 65 to 68 = Mon 28 Dec to Wed 30 Dec 2026, week 14; the sponsor's limit is day 70 = Fri 1 Jan).

**Critical paths** (total float 0): there are two that join at A19. Both are 68 d long including the 5 d reserve (63 d without it).

- Path 1: A01 A02 A03 A04 A08 A09 A10 A11 A13 A18 A19 A24 A22 = 68 d
- Path 2: A01 A02 A03 A04 A08 A09 A10 A11 A13 A21 A19 A24 A22 = 68 d (A21 FS-2 after A13 and A18 SS+4 after A13 both end on day 52)

**Near-critical** (within 3 d): A01-A02-A03-A04-A08-A09-A10-A11-A13-A23-A24-A22 (67 d), A01-A02-A03-A04-A08-A09-A10-A12-A13-A18-A19-A24-A22 (66 d), A01-A02-A03-A04-A08-A09-A10-A12-A13-A21-A19-A24-A22 (66 d), A01-A02-A03-A04-A08-A09-A10-A12-A13-A23-A24-A22 (65 d). A23 (UML set) has total float 1 d, A12 has 2 d, A15 and A16 3 d: a one-day slip of A23 makes it critical.

**Activities with large float:** A05 TF 10 d (before levelling, see levelling-notes.md), A06 and A07 TF 25 d, A14 TF 20 d, A17 TF 11 d. Free float never exceeds total float (checked for every row of cpm-table.csv).

## Probability of finishing on time (PERT)

Critical path 1 is used because its variance is larger than that of path 2 (10.78 against 10.11). The 5 d reserve is not work, so it is left out of E_path.

Sum of var of the critical activities = 0.11 + 0.44 + 0.25 + 1.00 + 0.25 + 0.44 + 1.36 + 1.78 + 1.78 + 1.36 + 1.78 + 0.11 + 0.11 = 10.78

sigma_path = sqrt(10.78) = 3.28 d; E_path (PERT means, unrounded, with the SS and FS links applied) = 63.5 d

P(all work including the pilot by day 70): Z = (70 - 63.5) / 3.28 = 1.98 -> **98 %**

P(pre-pilot work by day 65, the last day the pilot can start): E = 63.5 - 3.0 = 60.5, Z = (65 - 60.5) / 3.28 = 1.37 -> **91 %**

Path 2 for comparison: E = 63.2 d, sigma = 3.18 d, P(by day 70) = 98 %.

The project duration (68 d) does not exceed 65 d + the 3 d pilot, so no activity has to be shortened in this task. The deadline of day 70 is met with 2 d to spare; the challenge asks what happens if it moves to day 60.
