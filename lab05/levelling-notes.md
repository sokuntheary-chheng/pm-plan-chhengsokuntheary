# Levelling notes · schedule baseline v1.0

Version: v1.0
Date: 2026-10-09
Author: Chheng Sokuntheary

Sources: [activity-list.csv](activity-list.csv), [cpm-table.csv](cpm-table.csv), [critical-path.md](critical-path.md), [gantt.md](gantt.md), [histogram-before.png](histogram-before.png), [histogram-after.png](histogram-after.png)

## Tool used

ProjectLibre is a desktop program and could not be driven in this environment, so `schedule.pod` is **not** part of this submission. The lab's fallback was used instead: the schedule is the Mermaid `gantt` of [gantt.md](gantt.md) (rendered to gantt.png), and the two resource histograms were drawn by a script from the same CPM result (8 h per assigned day, red above 8 h). The numbers are those of the hand calculation of Task 3; to reproduce them in ProjectLibre, enter the 24 activities of activity-list.csv with the durations of [estimates.csv](estimates.csv), the predecessors with their SS, FF and lag columns, the four students at 100 % and the lecturer at 10 %, and compare the finish date with cpm-table.csv.

## Over-allocations found (histogram-before.png)

Resources: S1, S2 (backend), S3, S4 (frontend), 8 h per day each; owners as in Task 1, with the second person of A18 and A19 as in the people column of Task 2. Calendar: Mon to Fri, no holidays modelled (the deck ignores them too, so the dates can differ by a few days from a calendar with holidays).

| # | Over-allocation | Option chosen | Float | End date |
|---|-----------------|---------------|-------|----------|
| 1 | S1 d18-29 (A05 + A08, A09, A10) | A05 moved to S3 (free until d30); duration 11 to 12 d because S3 has less backend practice | TF 10 to 9 | 68 d (same) |
| 2 | S4 d39-41 (A13 + A17) | A17 moved to S1 (free from d33) | TF 11, unchanged | same |
| 3 | S4 d43-49 (A13 + A18) and S2 d43-46 (A16 + A18) | A18 done by S2 alone (people 2 to 1, duration unchanged, effort 144 h to 72 h); A16 moved to S1 (free d33-47) | A18 critical, A16 TF 6 | same |
| 4 | S3 d47-49 (A13 + A20) | A20 delayed by 2 d inside its float (starts d49, ends d54) | TF 6 to 4 | same |
| 5 | S1 d49-52 (A21 + A23) | A23 moved to S4 (free from d49) | TF 1, unchanged | same |
| 6 | S1 d52-57 (A19 + A23) | A19 done by S2 alone (people 2 to 1, duration unchanged, effort 96 h to 48 h) | A19 critical | same |

After levelling no student is above 8 h per day (histogram-after.png). The project still ends on day 68.

## Differences from the estimates (note required by the rubric)

- A05 lasts 12 d in the Gantt and the baseline, 11 d in estimates.csv (decision 1).
- A18 and A19 have one person in the Gantt, two in estimates.csv (decisions 3 and 6): the effort total of estimates.csv (1 448 h) becomes 112 h smaller in the levelled plan: 1 448 h - 72 h (A18) - 48 h (A19) + 8 h (A05 at 12 d) = 1 336 h; the Lab-06 budget uses the levelled plan.
- A20 starts on d49, not on d47 (decision 4); A16, A17 and A23 changed owner but not duration.

## CPM cross-check against Task 3

The Mermaid schedule is computed from the same links as cpm-table.csv: finish of A22 = day 68 = Wed 30 Dec 2026, cpm-table.csv EF of A22 = 68 d. Difference: none (no holiday is modelled). A hand-typed date appears only for the start of activities with lags, leads, SS or FF links, which Mermaid cannot express; every one of them was recomputed from cpm-table.csv.

## Pilot in week 14

The pilot (A22) starts after the 5-day reserve (a visible bar `Reserve 5 d` owned by the PM, the FS+5 of Task 1): Mon 28 Dec to Wed 30 Dec (days 65 to 68), inside week 14 (Mon 28 Dec to Fri 1 Jan). No start constraint is used. Baseline 0 is [baseline.csv](baseline.csv).

