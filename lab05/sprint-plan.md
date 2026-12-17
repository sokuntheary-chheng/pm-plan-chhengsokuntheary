# Sprint plan · Realtime Quiz

Version: v1.0
Date: 2026-10-09
Author: Chheng Sokuntheary

Sources: [activity-list.csv](activity-list.csv), [cpm-table.csv](cpm-table.csv), [baseline.csv](baseline.csv), [lab03/tailoring-decision-record.md](../lab03/tailoring-decision-record.md) (hybrid life cycle, two-week sprints)

**Rule used to place an activity in a sprint:** the sprint in which its early start (ES of the levelled baseline) falls; an activity that starts on the last day of a sprint is planned in the next sprint (A03, A13, A14, A17, A20 and A23 start on day 9, 39, 29, 39, 49 and 49). An activity is never placed in a sprint that ends before its ES. Sprint 0 holds the planning activities (no points); A22 is the pilot fortnight. **Capacity check:** 4 students x 10 days x 4 h = 160 h, focus factor 75 % = 120 h, 5 h per point = **24 points per sprint**. Points are story points (planning poker), not hours.

| Sprint | Weeks | Dates | Goal | Activities (id) | Points | Capacity check |
|---|---|---|---|---|---:|---|
| Sprint 0 | 1-2 | Mon 28 Sep to Fri 09 Oct | Charter signed, plan and baseline approved (M1) | A01, A02 | 0 | n/a (no points) |
| Sprint 1 | 3-4 | Mon 12 Oct to Fri 23 Oct | Repository, CI, schema, auth and quiz API started; session design done | A03 (2), A04 (6), A05 (7), A06 (5), A08 (4) | 24 | 24 of 24: full |
| Sprint 2 | 5-6 | Mon 26 Oct to Fri 06 Nov | Quiz editor pages and the session core: registry, join by code, open/close and timer | A07 (6), A09 (7), A10 (11) | 24 | 24 of 24: full |
| Sprint 3 | 7-8 | Mon 09 Nov to Fri 20 Nov | STOMP client, scoring and leaderboard, nickname join, history and analytics | A11 (9), A12 (5), A14 (4), A15 (6) | 24 | 24 of 24: full |
| Sprint 4 | 9-10 | Mon 23 Nov to Fri 04 Dec | Host console and play pages (MVP, M2), export, notifications, tests started, deployment | A13 (10), A16 (3), A17 (2), A18 (6), A21 (3) | 24 | 24 of 24: full |
| Sprint 5 | 11-12 | Mon 07 Dec to Fri 18 Dec | Load test, user guide, UML set and hand-over package; hardening | A19 (8), A20 (5), A23 (6), A24 (5) | 24 | 24 of 24: full |
| Pilot fortnight | 13-14 | Mon 21 Dec to Fri 01 Jan | Reserve (5 d), M3 ready for pilot, pilot with 50 students (M4) | A22 | 0 | n/a (no points) |

Sprints 1 to 5 sum to **120 points** (5 x 24). Every activity of activity-list.csv appears in exactly one row. The activities of one sprint may start in the sprint before only through their float; A13 (10 points) and A18 (6 points) are critical and are the first items of sprint 4.

## Release forecast (velocity range 20 to 25 points per sprint)

| Velocity | Sprints for 120 points | Complete in | Fits before the pilot (week 13 and 14)? | MVP = Must scope, 96 points of sprints 1 to 4, week 10 |
|---:|---:|---|---|---|
| 25 | 120 / 25 = 4.8, so 5 | end of sprint 5 (week 12) | yes, 2 weeks to spare | 4 sprints x 25 = 100 points: **holds** |
| 22 (middle) | 120 / 22 = 5.5, so 6 | end of sprint 6 (week 14) | no, sprint 6 uses the pilot fortnight | 4 x 22 = 88: 8 points short, **slips to week 12** |
| 20 | 120 / 20 = 6 | end of sprint 6 (week 14) | no | 4 x 20 = 80: 16 points short, slips to week 12 or 14 |

**Range: 5 to 6 sprints, release complete in week 12 to 14.** The week-10 MVP milestone (M2) holds only if the team reaches the top of the range (24 points or more per sprint, the capacity of the plan); at the velocity of similar teams (20 to 25) it holds in one case out of the range and is at risk otherwise. The consequence for the plan is the sprint 5 content: A19, A20, A23 and A24 are documents and the load test, so they can move into the reserve weeks only by using the 5-day reserve, which is why the reserve is kept visible. If the velocity of sprint 1 is below 20, the PM raises it at the next sprint review and asks the sponsor to move the Should items of sprint 3 and 4 (A15, A16, A17: 3 + 4 + 2 = 9 points) to Could, as the constraint analysis of Lab-02 allows.
