# Schedule management plan · Realtime Quiz

Version: v1.0
Date: 2026-11-20
Author: Chheng Sokuntheary

Sources: [activity-list.csv](activity-list.csv), [baseline.csv](baseline.csv), [sprint-plan.md](sprint-plan.md), [variance-report.md](variance-report.md), [lab04/change-control.md](../lab04/change-control.md), [lab03/governance.md](../lab03/governance.md)

## 1. Scheduling method

Critical path method for the predictive frame (activities, dependencies, three-point estimates, floats) with the sprints of the hybrid life cycle of Lab-03 inside it (sprint-plan.md). The network is the logic, the sprints are time-boxes; an activity is never planned in a sprint that ends before its early start.

## 2. Tool and file

The schedule is held in [activity-list.csv](activity-list.csv) (logic), [estimates.csv](estimates.csv) and [estimates.xlsx](estimates.xlsx) (durations), [cpm-table.csv](cpm-table.csv) (hand CPM), [gantt.md](gantt.md) (Mermaid Gantt) and [baseline.csv](baseline.csv) (Baseline 0). ProjectLibre was not available; the Mermaid Gantt is the working schedule and the CSV files are the source. No start or finish date is typed except for activities with lags, which are computed from cpm-table.csv.

## 3. Units and calendar

Working days of one owner at 100 %, Monday to Friday, 8 h per day. Week 1 starts Mon 28 Sep 2026; day 0 is the start of that day; 70 working days to Fri 1 Jan 2027; the pilot is in week 14 (Mon 28 Dec to Fri 1 Jan). Public holidays and the exam week are not modelled (the dates can move by a few days in a calendar with holidays); the PM adds them when the institute publishes them.

## 4. Estimating approach

Three-point estimates (O, M, P), PERT mean E = (O + 4M + P) / 6, sigma = (P - O) / 6, duration rounded to whole days with ROUND (no hidden padding). The students estimate: each writes M alone, the team agrees O and P in one session (for new technology P is at least 1.5 x M). The PM checks the 8 to 80 hour rule and the totals.

## 5. Reserve policy

One visible reserve of 5 working days (FS+5 before the pilot, bar `Reserve` in the Gantt, owner: the PM). It was sized as roughly one sigma of the critical path (3.3 d, rounded up to 5 d to cover the near-critical A23 and A12 paths) so that P(pilot on day 65) is above 90 %. No other padding is allowed in estimates. The PM may spend the reserve to absorb a slip on the critical path and reports it in the weekly status; spending the last 2 days needs a re-planning decision (variance-report.md).

## 6. Control thresholds

- Critical-path variance of more than 2 days: escalated to the sponsor within one week.
- Reserve left below 2 days: option 2 or 3 of the re-planning options is decided by the PM and the sponsor at the next status date.
- A near-critical activity (float 3 d or less) that slips by more than its float is reported as critical.
- Activity variance of more than 3 days on any activity: written cause in the variance report.
- Milestone M2 (MVP) or M4 (pilot) moving by any amount: written approval of the sponsor within 5 working days (charter section 9).

## 7. Reporting cadence

A weekly status every Friday (status date = that Friday): variances against baseline.csv, forecast of the critical path, reserve used and left, the PERT probability of the pilot date, and the decisions needed. Every second Friday it is shown at the sprint review with the burnup (burnup.md). The four gates of Lab-03 keep their dates.

## 8. Rule for changing the baseline

The baseline (baseline.csv, Baseline 0) never changes silently. A new baseline v1.1 needs a change request through the integrated change control of Lab-04 (CCB: sponsor, PM, one developer), the impact on the critical path and the reserve in the request, and the sponsor's approval; the old baseline stays in Git history and in the variance reports. A change of the scope baseline (for example CR-001 with its work package 4.5 and activity A14) is applied to the activity list in the same commit.
