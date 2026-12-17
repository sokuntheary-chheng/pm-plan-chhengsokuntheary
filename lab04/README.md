# Lab-04: scope statement, WBS and WBS dictionary · Realtime Quiz

Version: v1.1
Date: 2026-11-18
Author: Chheng Sokuntheary

This lab turns the Realtime Quiz charter and the case-study brief into the **scope baseline v1.1**: 44 requirements, 21 user stories (86 points) with Gherkin criteria, a scope statement with 8 deliverables, a WBS with 8 branches and 23 work packages (522 h), a traceability matrix of 48 rows, a change control procedure and two change requests. CR-001 (anonymous joining with a nickname, 12 h) was approved and applied, which raised the baseline from v1.0 to v1.1; CR-002 (free-text question type, 54 h) was rejected. The challenge adds a story map with three release slices reconciled with the WBS and a sprint 1 scope validation record.

## Files

| File | Description |
| ---- | ----------- |
| [requirements.csv](requirements.csv) | register of 44 requirements (FR-A, FR-Q, FR-S, FR-C, FR-R, FR-N, NFR, TR, PR) with priority, verification and status |
| [user-stories.md](user-stories.md) | 21 stories with Gherkin scenarios, INVEST check of three stories and the coverage table |
| [scope-statement.md](scope-statement.md) | product scope, 8 deliverables, acceptance criteria, 11 exclusions, constraints, 6 assumptions, approval block and change history |
| [wbs.csv](wbs.csv) | the WBS source: 8 branches and 23 work packages with owner, hours and deliverable |
| [wbs.mmd](wbs.mmd) | Mermaid mindmap generated from wbs.csv |
| [wbs.png](wbs.png) | exported image of wbs.mmd |
| [wbs-dictionary.md](wbs-dictionary.md) | five dictionary entries (2.1, 2.3, 4.2, 4.3, 8.1) and the 100 percent rule check |
| [traceability-matrix.csv](traceability-matrix.csv) | requirement, story, work package and test idea, one row per pair |
| [traceability-checks.xlsx](traceability-checks.xlsx) | the RTM and the WBS as two sheets with the COUNTIF check columns |
| [traceability-report.md](traceability-report.md) | counts, forward and backward checks, gaps, orphans and decisions |
| [change-control.md](change-control.md) | CCB, thresholds, service level, states, form and change log |
| [change-requests/CR-001.md](change-requests/CR-001.md) | anonymous joining with a nickname: impact analysis and decision (approved) |
| [change-requests/CR-002.md](change-requests/CR-002.md) | free-text question type: impact analysis and decision (rejected) |
| [scope-management-plan.md](scope-management-plan.md) | how scope is defined, maintained, validated and controlled, and the baseline table |
| [story-map.md](story-map.md) | challenge: backbone, three release slices and the reconciliation with the WBS |
| [scope-validation-checklist.md](scope-validation-checklist.md) | challenge: eight-item checklist and the signed sprint 1 record |
| README.md | this file |

## Inputs reused

| Input | File | Version / tag |
| ----- | ---- | ------------- |
| Project charter | [lab01/project-charter.md](../lab01/project-charter.md) | v1.0, commit ce1fad2 |
| Constraint analysis | [lab02/constraints.md](../lab02/constraints.md) | v0.1, commit 27f8687 (the 560 h and 10 h per week of the Lab-02 recap are used instead of the charter's 490 h) |
| Feature list | [lab02/features.csv](../lab02/features.csv) | commit 9e12826 (hours and F-ids behind the Must, Should and Could classes) |
| Life cycle decision | [lab03/tailoring-decision-record.md](../lab03/tailoring-decision-record.md) | TDR-01, commit d154312 (the lab text calls it life-cycle-decision.md) |
| Sprint calendar and sprint 1 backlog | [lab03/scrum-setup.md](../lab03/scrum-setup.md), [lab03/sprint-1-backlog.csv](../lab03/sprint-1-backlog.csv) | commits 2063ece and the Lab-03 backlog: sprint dates, gates and B-01 to B-07 are reused as they are |

No earlier deliverable was missing, so no fallback value of the lab's Setup table was used. The Lab-03 calendar (sprint 1 in weeks 4-5, MVP in week 7) differs from the fallback calendar of the lab text (sprint 1 in weeks 2-3); the Lab-03 calendar is used throughout.

## Baseline

| Item | Value |
| ---- | ----- |
| Scope baseline version | v1.1 (v1.0 approved at gate G1 on 2026-10-19) |
| Sponsor approval date | 2026-11-18, Head of IT |
| Git tag | `scope-v1.1` (and `scope-draft` for the draft of Task 3) |
| Work packages / hours | 23 packages, 522 h of the 560 h cap; reserve 38 h |
| Stories / RTM rows | 21 stories, 48 RTM rows |
| CCB decisions | CR-001 approved on 2026-11-18, CR-002 rejected on 2026-11-25 |

## Change log

| Date | Version | Change |
| ---- | ------- | ------ |
| 2026-10-19 | v1.0 | Scope baseline approved at G1: 22 work packages, 510 h, 20 stories, 43 requirements |
| 2026-11-18 | v1.1 | CR-001 applied: FR-S12, US-21, work package 4.5 (+12 h), one RTM row, exclusion removed, scope statement bumped to v1.1 |
| 2026-11-25 | v1.1 | CR-002 rejected: log updated only, baseline unchanged |
