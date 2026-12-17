# Scope validation checklist and sprint 1 sign-off · Realtime Quiz platform

Version: v1.0
Date: 2026-11-02
Author: Chheng Sokuntheary

Sources: [scope-statement.md](scope-statement.md), [wbs.csv](wbs.csv), [wbs-dictionary.md](wbs-dictionary.md), [lab03/sprint-1-backlog.csv](../lab03/sprint-1-backlog.csv), [lab03/challenge/sprint-1-planning.md](../lab03/challenge/sprint-1-planning.md), [change-control.md](change-control.md)

## Checklist (run at every sprint review)

- [ ] 1. Acceptance criteria of every work package in the sprint were written (Gherkin or measurable value) before the sprint started and are in the sprint backlog.
- [ ] 2. The judge named in the scope statement (Head of IT, or lecturer for D3, D5 and D7) is present, or has delegated in writing.
- [ ] 3. Each deliverable is shown running in the staging environment, not on a developer laptop, on a desktop and on a phone-sized viewport.
- [ ] 4. Evidence is attached to the record for every criterion (CI run, test report, screenshot or demo note).
- [ ] 5. Every work package gets one result: Accepted, Rejected or Conditionally accepted; a package is Accepted only if all its criteria pass.
- [ ] 6. Every non-acceptance has a follow-up with an owner and a date; a conditional acceptance without both counts as a rejection.
- [ ] 7. Defects (the criterion is not met: rework inside the baseline) are separated from scope wishes (the baseline does not contain it: change request), and each wish is either logged for the CCB or dropped on the record.
- [ ] 8. The record is signed and dated by the judge and the PM, and the sprint's accepted packages are listed for the PM's hours and progress report.

## Sprint 1 record · date: 2026-11-02 · judge: Head of IT (role played by Chheng Sokuntheary)

This is a simulated review, played alone in the roles of the Head of IT and the team. The work packages are the ones planned for sprint 1 in [lab03/scrum-setup.md](../lab03/scrum-setup.md): the backlog B-01 to B-07 (30 points, 25 delivered, B-05 returned to the product backlog, see the burndown of Lab-03).

| # | WBS | Criterion | Evidence | Result | Follow-up |
|---|-----|-----------|----------|--------|-----------|
| 1 | 2.1 Repository, Maven build and CI pipeline | B-01: a fresh clone passes `./mvnw verify` in CI and the WebSocket health check answers a ping | CI run on the merge commit, shown live | Accepted | none |
| 2 | 2.2 Database schema and migrations | An empty PostgreSQL is migrated by Flyway to the current schema on application start | start-up log and Flyway history table shown | Accepted | none |
| 3 | 2.3 Accounts and JWT security | B-02, B-03, B-04: register returns 201 and the role; a token older than 12 h returns 401; a student gets 403 on an instructor page | JwtServiceTest, SecurityConfigTest and AuthControllerTest green in CI; live demo with two accounts | Accepted | none |
| 4 | 3.1 Quiz and question services | B-05: a quiz saved with title, description and visibility appears in the list with that visibility. B-07: a multi-answer question with two correct options scores full only if both are selected | live demo: B-07 passes; B-05 fails because the visibility chosen (public) is not stored, the list always shows private | **Rejected** (B-05 not met; B-07 met) | Quality problem, rework inside the baseline. Owner: Student A (owner of B-05). Fix and unit test by 2026-11-06; re-demo to the Head of IT at the walking skeleton demo on 2026-11-09. B-05 stays in the product backlog (5 points), counted at the sprint 2 planning |
| 5 | 3.2 Quiz editor pages | B-06: after moving the second question to first place and reloading, the new order is shown; the page shows a validation message for invalid data | live demo: reorder with the up and down buttons is saved and survives the reload; a question with 1 option shows the raw 400 JSON instead of a field message | **Conditionally accepted** (reorder accepted, validation message not) | Quality problem. Owner: Student B (owner of B-06). Show the field error "options" on the form by 2026-11-06; the PM checks it against criterion B-06 on 2026-11-09, no new review needed. If it is not fixed by then the package becomes Rejected |

Work packages not planned for sprint 1, so **not reviewed**: 4.1 to 4.4 (live sessions), 5.1 to 5.3 (analytics, export, notifications), 6.1 to 6.3 (tests, load test, deployment), 7.1 and 7.2 (documents), 8.1 and 8.2 (pilot). Work package 1.1 (charter and plan) was accepted at gate G1 on 2026-10-19.

### Scope observations (not defects)

| # | Observation | Classification | Decision |
|---|-------------|----------------|----------|
| S1 | The Head of IT would like to reorder questions by drag and drop instead of the up and down buttons | Scope problem, not a defect: the criterion of FR-Q2 says the new order is saved; the team put drag and drop out of scope at planning poker on 2026-10-20 | No rework. The PM offers the wish to the sponsor as a change request; the Head of IT decides not to raise one now (it would cost about 8 h of a package that is already accepted); noted for a version 2.0 list in the lessons learned (1.3) |

### Summary and signatures

Reviewed: 5 work packages. Accepted 3, Conditionally accepted 1, Rejected 1. Quality problems: 2 (rework, no change request). Scope problems: 1 (no change request raised). Sprint 1 velocity for the burndown: 25 points (B-05 returned).

Signed: Head of IT (role played by Chheng Sokuntheary) · Project manager (Tal Tongsreng) · 2026-11-02
