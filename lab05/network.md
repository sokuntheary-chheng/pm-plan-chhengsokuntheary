# Network diagram · Realtime Quiz schedule

Version: v1.0
Date: 2026-10-08
Author: Chheng Sokuntheary

Sources: [activity-list.csv](activity-list.csv), [estimates.csv](estimates.csv), [cpm-table.csv](cpm-table.csv). Durations are the rounded PERT durations of Task 2 (before levelling). Arrows are FS unless the label says otherwise; red nodes have total float 0 (critical). Exported image: [network.png](network.png).

```mermaid
flowchart LR
  S((Start))
  VPS(["VPS provisioned by IT dept<br/>external, day 40"])
  A01["A01 Charter<br/>4 d"]
  A02["A02 WBS and baseline<br/>5 d"]
  A03["A03 Repo and CI<br/>3 d"]
  A04["A04 Schema<br/>6 d"]
  A05["A05 Auth and JWT<br/>11 d"]
  A06["A06 Quiz REST API<br/>7 d"]
  A07["A07 Quiz editor pages<br/>6 d"]
  A08["A08 Session design<br/>3 d"]
  A09["A09 SessionRegistry<br/>5 d"]
  A10["A10 Open/close, timer<br/>7 d"]
  A11["A11 STOMP client<br/>9 d"]
  A12["A12 Scoring, leaderboard<br/>4 d"]
  A13["A13 Host and play pages<br/>10 d"]
  A14["A14 Nickname join<br/>3 d"]
  A15["A15 History, analytics<br/>5 d"]
  A16["A16 CSV and PDF export<br/>4 d"]
  A17["A17 Toast<br/>2 d"]
  A18["A18 Integration tests<br/>9 d"]
  A19["A19 Load test<br/>6 d"]
  A20["A20 User guide<br/>5 d"]
  A21["A21 Deploy and runbook<br/>5 d"]
  A22["A22 Pilot<br/>3 d"]
  A23["A23 UML set<br/>8 d"]
  A24["A24 Hand-over package<br/>2 d"]
  S --> A01
  A01 --> A02
  A02 --> A03
  A03 --> A04
  A04 --> A05
  A04 --> A06
  A06 -- "SS+3" --> A07
  A04 --> A08
  A08 --> A09
  A09 --> A10
  A10 -- "SS+4" --> A11
  A10 --> A12
  A05 --> A13
  A11 --> A13
  A12 --> A13
  A05 --> A14
  A09 --> A14
  A12 --> A15
  A15 --> A16
  A11 --> A17
  A13 -- "SS+4" --> A18
  A18 --> A19
  A21 --> A19
  A07 --> A19
  A14 --> A19
  A16 --> A19
  A17 --> A19
  A18 -- "FF" --> A20
  A13 -- "FS-2" --> A21
  VPS -- "FS-2" --> A21
  A24 -- "FS+5" --> A22
  A13 --> A23
  A19 --> A24
  A20 --> A24
  A23 --> A24
  A22 --> E((End))
  classDef crit fill:#f8d7da,stroke:#c0392b,stroke-width:2px;
  class A01,A02,A03,A04,A08,A09,A10,A11,A13,A18,A21,A19,A24,A22 crit;
```
