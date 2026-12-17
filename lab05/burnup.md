# Release burnup · status end of Sprint 5

Version: v1.0
Date: 2026-12-18
Author: Chheng Sokuntheary

Sources: [sprint-plan.md](sprint-plan.md), [lab03/challenge/burndown.mmd](../lab03/challenge/burndown.mmd). Data given by the lab: scope 120 at S0, 125 from S2, 135 from S4; points done per sprint S1 21, S2 23, S3 19, S4 25, S5 22 (the chart shows the cumulative values). The last value of *done* is the forecast for S6 (velocity = the average).

```mermaid
xychart-beta
  title "Realtime Quiz MVP: scope vs done (story points)"
  x-axis [S0, S1, S2, S3, S4, S5, S6]
  y-axis "Story points" 0 --> 150
  line [120, 120, 125, 125, 135, 135, 135]
  line [0, 21, 44, 63, 88, 110, 132]
```

Upper line = scope, lower line = done (cumulative: 21, 44, 63, 88, 110, forecast 132).

Average velocity = (21 + 23 + 19 + 25 + 22) / 5 = 22.0 points per sprint
Remaining after S5 = 135 - 110 = 25 points; sprints needed = 25 / 22.0 = 1.14, so 2 sprints
Only one sprint (S6 = weeks 13 and 14, the pilot fortnight) is left before the end, so the release does **not** fit: forecast S6 = 110 + 22 = 132 of 135 points.
Points to defer: at least 3 points (135 - 132); at velocity 20 it is 5 points. Decision: move **5 points** (the safe figure) to "Could" and drop them from the release: the Should stories of the notification toast (A17, 2 points) and the PDF export part of A16 (3 points) are the candidates, because the pilot needs the CSV export but not the PDF or the toast.

**Scope growth** (the given data): +5 points at S2 and +10 at S4 = 15 points, 12.5 % of the original 120. The Lab-04 change log records only CR-001 (US-21, 3 points, approved on 2026-11-18); the other 12 points were added without a change request. That breaks the change control rule of [lab04/change-control.md](../lab04/change-control.md) (every new requirement id goes to the CCB): the PM must raise the 12 points as retrospective change requests or remove them, and it explains why the release does not fit.
