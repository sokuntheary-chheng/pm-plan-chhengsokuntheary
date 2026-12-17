# Scope management plan · Realtime Quiz platform

Version: v1.1
Date: 2026-11-18
Author: Chheng Sokuntheary

Sources: [scope-statement.md](scope-statement.md), [wbs.csv](wbs.csv), [wbs-dictionary.md](wbs-dictionary.md), [change-control.md](change-control.md), [lab03/governance.md](../lab03/governance.md)

This plan says how the scope of the Realtime Quiz project is defined, how the WBS is kept up to date, how the finished work is validated and how changes are controlled. Each sub-section names the Lab-04 file that implements it.

## 1. How scope is defined

The scope comes from the charter (high-level scope) and the case-study brief. It is made precise in three steps: the register [requirements.csv](requirements.csv) gives every requirement a stable id (FR-A1, NFR-1, PR-1), a priority (M, S, C) and a verification method; [user-stories.md](user-stories.md) turns the Must features into stories with Gherkin acceptance criteria and Fibonacci sizes; [scope-statement.md](scope-statement.md) fixes the product scope, the eight deliverables with measurable acceptance criteria, the exclusions, the constraints and the assumptions. Ids are never reused. The product owner (Student A) keeps the stories in order; the sponsor signs the scope statement.

## 2. How the WBS is maintained

[wbs.csv](wbs.csv) is the single source. [wbs.mmd](wbs.mmd) is generated from it by the Python snippet of the lab (and exported to wbs.png), so the two cannot drift. A work package is 8 to 80 hours, has a noun as name, one owner and one deliverable id. Every package gets an entry in [wbs-dictionary.md](wbs-dictionary.md) before its sprint planning; the dictionary ends with the 100 percent rule check (hours of the children equal the branch; every Must id in exactly one package). [traceability-matrix.csv](traceability-matrix.csv) and the spreadsheet [traceability-checks.xlsx](traceability-checks.xlsx) are re-run whenever wbs.csv or requirements.csv changes; the result is written to [traceability-report.md](traceability-report.md). The PM maintains the WBS; moving up to 8 h inside one branch needs no change request (change-control.md, section 2).

## 3. How scope is validated

Validation is done by the sponsor against the acceptance criteria of section 3 of the scope statement and the Gherkin scenarios of the stories. At every sprint review the checklist of [scope-validation-checklist.md](scope-validation-checklist.md) is run: criteria written before the sprint, evidence attached, the judge present, defects kept apart from scope changes, and a signed record per work package (Accepted, Rejected or Conditionally accepted, with an owner and date for the rework). The four gates G1 to G4 of [lab03/governance.md](../lab03/governance.md) validate the deliverables as a whole (G2 the 8 Must features, G4 the pilot). Validation is not control: a rejected work package is rework against the existing baseline; a wish for something the baseline does not contain is a change request.

## 4. How scope is controlled

All changes to the baseline go through [change-control.md](change-control.md): the CCB (Head of IT, PM, one developer), the thresholds (the PM alone up to 8 h from the reserve inside a Must feature; everything else by the CCB), a decision within five working days or before the next sprint planning, and one file per request in [change-requests/](change-requests/). An approved request updates, in the same commit, requirements.csv, user-stories.md, wbs.csv and wbs.mmd, wbs-dictionary.md, traceability-matrix.csv, the scope statement version and its change history, and the change log; a rejected or deferred request changes only the log. The reserve (560 h cap minus the WBS total) is shown in the change log after each decision. Applied so far: CR-001 approved (v1.1), CR-002 rejected.

## Baseline table

| Document | Version | Date approved by the sponsor | Git tag |
| -------- | ------- | ---------------------------- | ------- |
| scope-statement.md | v1.1 | 2026-11-18 (v1.0: 2026-10-19 at G1) | scope-v1.1 |
| wbs.csv (with wbs.mmd and wbs.png) | v1.1 | 2026-11-18 (v1.0: 2026-10-19 at G1) | scope-v1.1 |
| wbs-dictionary.md | v1.1 | 2026-11-18 (v1.0: 2026-10-19 at G1) | scope-v1.1 |

The draft state of Task 3 (before the sponsor approval) carries the tag `scope-draft`.
