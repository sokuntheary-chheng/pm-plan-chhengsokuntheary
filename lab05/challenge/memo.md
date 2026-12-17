# Memo to the sponsor · pilot in week 12 instead of week 14

Version: v1.0
Date: 2026-10-12
Author: Chheng Sokuntheary

To: Head of the IT department · From: project manager's team · Decision needed by **Fri 16 Oct 2026**

**Recommendation.** Do not compress the whole schedule. Run a **reduced pilot on the open day in week 12** (20 students, the Must features only, on the deployed application) and keep the **full pilot with 50 students in week 14**. It costs about 16 hours (160 USD), has a PERT probability of about 84 % of being done by Fri 18 Dec and puts no pressure on the quality floor. Moving the full pilot into week 12 is possible (option 1) but costs 42 extra hours (420 USD), uses five fast-tracked links with rework risk and only 0 of 10 simulation runs (30 % by PERT) finish by day 60.

## The request

On Mon 12 Oct (week 3) the sponsor asked for the pilot to finish by day 60 (Fri 18 Dec) because the department's open day is in week 12. The levelled baseline ends on day 68 (pilot Mon 28 Dec to Wed 30 Dec); it has to save **8 working days** with the same scope. Numbers below come from [compression.csv](compression.csv) and [monte-carlo.csv](monte-carlo.csv); the baseline is [../baseline.csv](../baseline.csv).

## Options

| | Option 1: full pilot in week 12 (compress) | Option 2: reduced pilot in week 12, full pilot week 14 (recommended) | Option 3: keep week 14 |
|---|---|---|---|
| Cost | 42 h extra = 420 USD at 10 USD/h (rate of Lab-06 not known yet) | about 16 h (smoke test, 20 accounts, stand-by) = 160 USD | 0 |
| Probability | 0 of 10 runs by day 60; PERT: E = 61.8 d, sigma = 3.56 d, Z = -0.51, 30 % | PERT: deployed app + 2 d smoke test + 3 d pilot: E = 57.2 d against day 60, Z = 0.99, 84 % | 98 % by day 70 (critical-path.md) |
| Main risks | 4 fast-tracked links (rework), 2 critical paths at once, the tests and the load test are shortened; the quality floor is at risk | the open day shows fewer features and the audience is smaller; the 50-student numbers come two weeks later | the department misses the open day |
| Scope | unchanged | pilot scope reduced to 20 students and the Must features | unchanged |

## Compression analysis (option 1)

Fast-tracking first (free in hours, paid in rework risk), then crashing the cheapest slope. After every step the forward pass was re-run and the critical activities are listed. After step 1 a second path (through A12) became critical, after step 3 the UML path (A23) and after step 4 the analytics and export path (A15, A16): each new path had to be shortened or kept short before the next day could be saved. In the crash steps A11 and A12 are critical side by side, so crashing A11 alone saves nothing (step 5) and the day appears with A12 (step 6); crashing A18 was tried and left out, because A21 (deployment, cannot be crashed) ends on the same day and A19 starts only when both are done.

| Step | Technique | Item | Days saved | Extra h | New duration | Critical activities after the step (reserve excluded) |
|---:|---|---|---:|---:|---:|---|
| 1 | fast-track | A10-A11 SS+4 -> SS+2 | 2 d | 0 h | 66 d | A01 A02 A03 A04 A08 A09 A10 A11 A12 A13 A18 A21 A19 A24 |
| 2 | fast-track | A11-A13 FS -> FS-2 (pages start before the client library ends) | 2 d | 0 h | 64 d | A01 A02 A03 A04 A08 A09 A10 A11 A12 A13 A18 A21 A19 A24 |
| 3 | fast-track | A13-A18 SS+4 -> SS+2 and A13-A21 FS-2 -> FS-4 (both paths must move) | 1 d | 0 h | 63 d | A01 A02 A03 A04 A08 A09 A10 A11 A12 A13 A23 A24 |
| 4 | fast-track | A13-A23 FS -> SS+5 (UML drawn while the pages are built) | 1 d | 0 h | 62 d | A01 A02 A03 A04 A08 A09 A10 A11 A12 A13 A15 A16 A18 A21 A19 A24 |
| 5 | crash | A11 STOMP client -1 d (10 h/d) | 0 d | 10 h | 62 d | A01 A02 A03 A04 A08 A09 A10 A12 A13 A15 A16 A18 A21 A19 A24 |
| 6 | crash | A12 Scoring, leaderboard -1 d (12 h/d) | 1 d | 12 h | 61 d | A01 A02 A03 A04 A08 A09 A10 A11 A12 A13 A15 A16 A18 A21 A19 A24 |
| 7 | crash | A19 Load test -1 d (20 h/d) | 1 d | 20 h | 60 d | A01 A02 A03 A04 A08 A09 A10 A11 A12 A13 A15 A16 A18 A21 A19 A24 |

Total: **8 d saved for 42 h** (420 USD); new project duration 60 d; critical path after the last step: A01 A02 A03 A04 A08 A09 A10 A11 A12 A13 A15 A16 A18 A21 A19 A24 (two parallel paths, via A18 and via A21, plus A12 and A11 side by side).

## Simulation and PERT

Monte Carlo, 10 runs of the compressed schedule: each run draws R = RAND() and a triangular duration for the 17 critical and near-critical activities (A01, A02, A03, A04, A08, A09, A10, A11, A12, A13, A15, A16, A18, A19, A21, A23, A24) with the O, M, P of estimates.csv (minus the crashed day), then the full forward pass gives the project duration (the 5 d reserve is kept). **0 of 10 runs finish by day 60**, so the estimated probability is close to 0 % (the ten durations range from 66.5 to 70.4 d, mean 68.7 d; ten runs resolve only steps of 10 %). Ten runs give a rough probability in steps of 10 %; the second estimate is PERT: E_path = 61.8 d, sigma = 3.56 d, Z = (60 - 61.8) / 3.56 = -0.51 -> 30 %. The simulation is much more pessimistic than PERT for two reasons: the mean of a triangular distribution, (O + M + P) / 3, is larger than the PERT mean (O + 4M + P) / 6 when P is far above M, and the compressed network has five or more paths that are critical or within 3 days of it, so the maximum over all paths is larger than the single path the PERT formula looks at (merge bias). Both say that the plan is more likely to miss day 60 than to meet it, and the simulation says that it is very unlikely to meet it. The formulas used are the triangular formula of the skeleton, `=IF(R<(M-O)/(P-O),O+SQRT(R*(P-O)*(M-O)),P-SQRT((1-R)*(P-O)*(P-M)))`, and `=IF(duration<=60,1,0)`; the random numbers are stored as values so that every reviewer sees the same rows.

## Decision needed

Please choose option 1, 2 or 3 by **Fri 16 Oct 2026**. If option 2 is chosen, the PM updates the baseline to v1.1 (new milestone "open-day pilot, 20 students", day 57 to 59) through a change request; if option 1 is chosen, a change request for the five fast-tracked links and the 42 h is raised and the reserve policy of the schedule management plan is amended.
