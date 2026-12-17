# Gantt chart · schedule baseline v1.0

Version: v1.0
Date: 2026-10-09
Author: Chheng Sokuntheary

Sources: [activity-list.csv](activity-list.csv), [estimates.csv](estimates.csv), [levelling-notes.md](levelling-notes.md), [baseline.csv](baseline.csv). This is the Mermaid fallback allowed by the lab because ProjectLibre cannot be run in this environment (see levelling-notes.md). Weekends are excluded; holidays are not modelled. Red bars are critical (total float 0), the owner after levelling is in brackets. Activities that start on a plain FS link use `after`; those with an SS, FF or lead link or a levelling delay (A07, A11, A13, A14, A16, A18, A20, A21, A23) carry the start date computed from the CPM, because Mermaid cannot express lags. Rendered image: [gantt.png](gantt.png).

```mermaid
gantt
  title Realtime Quiz · schedule baseline v1.0 (levelled)
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  tickInterval 1week
  excludes weekends
  todayMarker off
  section 1 Plan
  A01 Charter (PM) :crit, a01, 2026-09-28, 4d
  A02 WBS and baseline (PM) :crit, a02, after a01, 5d
  M1 Plan approved :milestone, m1, after a02, 0d
  section 2 Build
  A03 Repo and CI (S2) :crit, a03, after a02, 3d
  A04 Schema (S1) :crit, a04, after a03, 6d
  A05 Auth and JWT (S3) :a05, after a04, 12d
  A06 Quiz REST API (S2) :a06, after a04, 7d
  A07 Quiz editor pages (S4) :a07, 2026-10-27, 6d
  A08 Session design (S1) :crit, a08, after a04, 3d
  A09 SessionRegistry (S1) :crit, a09, after a08, 5d
  A10 Open/close, timer (S1) :crit, a10, after a09, 7d
  A11 STOMP client (S3) :crit, a11, 2026-11-09, 9d
  A12 Scoring, leaderboard (S2) :a12, after a10, 4d
  A13 Host and play pages (S3) :crit, a13, after a05 a11 a12, 10d
  M2 MVP session runs end to end :milestone, m2, after a13, 0d
  A14 Nickname join (S2) :a14, after a05 a09, 3d
  A15 History, analytics (S2) :a15, after a12, 5d
  A16 CSV and PDF export (S1) :a16, after a15, 4d
  A17 Toast (S1) :a17, after a11, 2d
  section 3 Verify and pilot
  A18 Integration tests (S2) :crit, a18, 2026-11-26, 9d
  A21 Deploy and runbook (S1) :crit, a21, 2026-12-02, 5d
  A19 Load test (S2) :crit, a19, after a18 a21 a07 a14 a16 a17, 6d
  A20 User guide (S3) :a20, 2026-12-04, 5d
  A23 UML set (S4) :a23, after a13, 8d
  A24 Hand-over package (S2) :crit, a24, after a19 a20 a23, 2d
  Reserve 5 d (PM) :res, after a24, 5d
  M3 Ready for pilot :milestone, m3, after res, 0d
  A22 Pilot (PM) :crit, a22, after res, 3d
  M4 Pilot done :milestone, m4, after a22, 0d
```
