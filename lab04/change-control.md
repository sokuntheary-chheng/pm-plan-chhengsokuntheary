# Change control procedure · Realtime Quiz platform

Version: v1.1
Date: 2026-11-18
Author: Chheng Sokuntheary

Sources: [lab01/project-charter.md](../lab01/project-charter.md) (section 9, PM authority), [lab02/change-requests.md](../lab02/change-requests.md), [lab03/governance.md](../lab03/governance.md), [scope-statement.md](scope-statement.md), [scope-management-plan.md](scope-management-plan.md)

## 1. Change control board (CCB)

| Member | Role in the CCB | Decides |
| ------ | --------------- | ------- |
| Head of the IT department | Sponsor, chair | approves or rejects every change to scope, dates or cash |
| Tal Tongsreng | Project manager, secretary | prepares the impact analysis, keeps the change log, applies the decision to the baseline |
| One developer (the owner of the affected work package; Student B for CR-001 and CR-002) | Member | confirms the estimate and the technical impact |

A quorum is the sponsor, the PM and one developer. The decision is by consent; if there is none, the sponsor decides.

## 2. Thresholds

| Change | Who decides |
| ------ | ----------- |
| Clarifying a story or a scenario without new work; moving up to 8 h between work packages of the same branch; swapping tasks of equal size (charter section 9) | PM alone, noted in the sprint report |
| Using 8 h or less of the management reserve for work inside a Must feature, with no change to milestones | PM alone, then reported to the sponsor at the next sprint review |
| Any new requirement id, any item removed from the exclusions, any work package added or deleted | CCB |
| More than 8 h of management reserve in one change, or more than 24 h in total | CCB |
| Any change to a Must feature, the MVP demo date (week 7), the pilot date (week 14), the 560 h or 200 USD caps, or the quality floor | CCB, and the sponsor's written approval within 5 working days (charter section 9) |

## 3. Service level

The CCB decides within five working days after the form is complete, or before the next sprint planning if that is earlier. A request that is not decided in time is escalated by the PM to the sponsor in writing. The urgent path (production problem during the pilot) allows a decision by e-mail within one working day and is recorded afterwards.

## 4. States of a request

Submitted → Under analysis → Approved / Rejected / Deferred → Implemented → Closed.

| State | Meaning |
| ----- | ------- |
| Submitted | Form received with requester, date and reason |
| Under analysis | The team writes the impact analysis (scope, time, cost, quality, risk, two alternatives) |
| Approved | CCB decision recorded; the baseline is updated and the version is bumped |
| Rejected | CCB decision recorded; nothing changes except the log |
| Deferred | Not now; the CCB names the date or the milestone when it is looked at again; nothing changes except the log |
| Implemented | The work is done and accepted against the new acceptance criteria |
| Closed | The requester is told, the log row is complete, the Git tag is set |

## 5. Form template

Every request is a file `change-requests/CR-00n.md` with these parts: title and status, requester, date submitted and priority; description and reason; requirements affected; impact analysis (scope, time, cost, quality, risk, alternatives); CCB decision (date, attendees, decision, rationale, conditions, baseline version after the change). The blank form is the structure of [change-requests/CR-001.md](change-requests/CR-001.md).

## 6. Change log

| id | title | requester | date | decision | baseline version |
| -- | ----- | --------- | ---- | -------- | ---------------- |
| [CR-001](change-requests/CR-001.md) | Add anonymous joining with a nickname | Head of IT | 2026-11-16 | Approved on 2026-11-18 | v1.1 |
| [CR-002](change-requests/CR-002.md) | Add a free-text question type graded by the instructor | A lecturer of the IT department | 2026-11-19 | Rejected on 2026-11-25 | v1.1 (unchanged) |

Management reserve against the 560 h cap: 50 h at v1.0, 38 h after CR-001, 38 h after CR-002.
