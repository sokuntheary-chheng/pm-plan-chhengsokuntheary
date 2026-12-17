# Lab-05: scheduling and time management · Realtime Quiz

Version: v1.0
Date: 2026-11-20
Author: Chheng Sokuntheary

This lab turns the work packages of Lab-04 into a schedule: 24 activities (verb phrases, 8 to 80 h), four milestones, three-point estimates with PERT, the network with forward and backward pass by hand, a levelled schedule with a visible 5-day reserve so that the pilot lands in week 14, a sprint plan for 120 points, a burnup, a baseline and a variance report after a simulated slip. The critical path is **68 working days** (A01 A02 A03 A04 A08 A09 A10 A11 A13 A18 A19 A24 and the parallel path through A21); the pilot runs **Mon 28 Dec to Wed 30 Dec 2026** (days 65 to 68, week 14); the probability of finishing by day 70 is 98 % (PERT). The challenge shows that moving the pilot to week 12 needs 5 fast-tracked links and 42 extra hours for a very low chance, so the recommendation is a reduced open-day pilot.

## Files

| File | Description |
| ---- | ----------- |
| [activity-list.csv](activity-list.csv) | 24 activities with work package, predecessors, relationship, lag, owner and a checkable result |
| [milestones.csv](milestones.csv) | M1 to M4 with observable criteria, target weeks and predecessors |
| [estimates.csv](estimates.csv) | O, M, P, PERT E, sigma, var, duration, people and effort per activity, with a totals row |
| [estimates.xlsx](estimates.xlsx) | the same sheet with live formulas (E, sigma, var, ROUND, effort, SUM) |
| [network.md](network.md) | Mermaid precedence network with durations, lags and the critical path in red |
| [network.png](network.png) | rendered image of the network |
| [cpm-table.csv](cpm-table.csv) | ES, EF, LS, LF, total float and free float by hand (Task 2 durations) |
| [critical-path.md](critical-path.md) | all 17 paths, the two critical paths, the near-critical ones and the PERT probabilities |
| [gantt.md](gantt.md) | Mermaid Gantt of baseline v1.0 (levelled); fallback for schedule.pod |
| [gantt.png](gantt.png) | rendered Gantt chart |
| [histogram-before.png](histogram-before.png) | resource histogram before levelling (red = over-allocated) |
| [histogram-after.png](histogram-after.png) | resource histogram after levelling (no red) |
| [levelling-notes.md](levelling-notes.md) | six levelling decisions, CPM cross-check, differences from the estimates, and why there is no .pod |
| [sprint-plan.md](sprint-plan.md) | sprints 0 to 5 and the pilot fortnight, 120 points, capacity check, release forecast |
| [burnup.md](burnup.md) | scope and done chart, velocity, remaining points and the descoping decision |
| [baseline.csv](baseline.csv) | Baseline 0: start, finish, duration and critical flag per activity and milestone |
| [variance-report.md](variance-report.md) | status of Fri 20 Nov 2026 after the simulated slip, forecast, reserve, probability and proposal |
| [schedule-management-plan.md](schedule-management-plan.md) | the eight sections of the plan |
| [check.py](check.py) | the self-check script of the lab (prints OK) |
| [challenge/compression.csv](challenge/compression.csv) | crash slopes and fast-track options of the critical activities |
| [challenge/monte-carlo.csv](challenge/monte-carlo.csv) | 10 simulation runs of the compressed schedule |
| [challenge/memo.md](challenge/memo.md) | sponsor memo with three options and a recommendation |
| README.md | this file |

`schedule.pod` is not included: ProjectLibre is a desktop program that could not be run here. The Mermaid Gantt and the script-drawn histograms replace it (see levelling-notes.md); to reproduce the .pod, enter the activity list and estimates in ProjectLibre and compare its finish date with cpm-table.csv.

## Inputs reused

| Input | File | Version / tag |
| ----- | ---- | ------------- |
| WBS and work packages | [lab04/wbs.csv](../lab04/wbs.csv) | v1.1, tag `scope-v1.1` (the work packages of Lab-04 were used, not the 16 packages of the lab recap; 1.2 sprint reviews and 1.3 closure are level-of-effort work and not scheduled as activities) |
| Scope statement | [lab04/scope-statement.md](../lab04/scope-statement.md) | v1.1 (deliverables D1 to D8) |
| Change control | [lab04/change-control.md](../lab04/change-control.md) | v1.1 (baseline rule of the schedule management plan) |
| Life cycle | [lab03/tailoring-decision-record.md](../lab03/tailoring-decision-record.md) | TDR-01, commit d154312 (the lab text calls it life-cycle-decision.md) |
| Charter | [lab01/project-charter.md](../lab01/project-charter.md) | v1.0, commit ce1fad2 |

## Differences from the earlier labs

- **Calendar.** This lab uses the calendar given in its own text (week 1 = Mon 28 Sep 2026, M1 in week 2, MVP in **week 10**, sprints 1 to 4 in weeks 3 to 10, sprint 5 in weeks 11 and 12, pilot in week 14). Lab-03 and Lab-04 used a different one (start 29 Sep, G1 on 19 Oct, MVP checkpoint G2 in week 7). The MVP milestone moves from week 7 to week 10 here; that is a change to be approved by the sponsor under the charter (section 9) and to be reflected in the gates of lab03/governance.md.
- **Effort.** Durations are working days of one owner at 100 % (8 h/day), as the lab prescribes; the total effort of 1448 h in estimates.csv (1 336 h after levelling) is therefore much larger than the 522 h of Lab-04, which assumed 10 h per student per week. The two are not reconciled in this lab; the budget of Lab-06 must pick one convention.
- **CR-001.** Activity A14 (nickname joining, work package 4.5) is part of baseline v1.0 although CR-001 was approved only on 2026-11-18; its float is 20 d, so it does not touch the critical path.

## Change log

| Date | Version | Change |
| ---- | ------- | ------ |
| 2026-10-09 | v1.0 | schedule baseline v1.0 added; MVP milestone moved to week 10; reserve of 5 days before the pilot |
| 2026-11-20 | v1.0 | variance report of week 8 added; baseline unchanged; M2 forecast in week 11, pilot holds |
