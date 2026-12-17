# Traceability report · v1.1

Version: v1.1 (v1.0 on 2026-10-19; re-run after CR-001 on 2026-11-18)
Date: 2026-11-18
Author: Chheng Sokuntheary

Sources: [requirements.csv](requirements.csv), [user-stories.md](user-stories.md), [wbs.csv](wbs.csv), [traceability-matrix.csv](traceability-matrix.csv), [traceability-checks.xlsx](traceability-checks.xlsx)

Requirements: 44 (35 Must, 9 Should, 0 Could) · Stories: 21 · RTM rows: 48 · Work packages: 23

## Forward check (Must requirement to work package)

35 of 35 Must ids have at least one RTM row with a work package that exists in wbs.csv (spreadsheet check `=COUNTIF(wbs.A:A;C2)` is 1 in every row; `traceability-checks.xlsx`, sheet RTM, column F).

Gaps found while building the matrix, and the decision taken:

- FR-S3 lobby: the story US-10 needs both the lobby events (server) and the lobby page. Decision: the id stays in one package (4.4, the page that shows the lobby); the server events are listed in the dictionary entry of 4.2 so that the double assignment is explained, not hidden.
- NFR-3 and NFR-4 (answer acknowledgement, countdown drift) first had no package. Decision: NFR-3 to 4.2 (the engine acknowledges), NFR-4 to 4.4 (the page draws the countdown); both are cited in US-14.
- NFR-6 (data on campus, Flyway only) first had no package. Decision: added to 2.2 Database schema and migrations, which would otherwise have been an orphan.
- TR-1 (instructor training) first had no package. Decision: assigned to 7.1 User guide and training handout, with the 45-minute session delivered inside 8.1.
- FR-S12 (nickname join) appeared with CR-001. Decision: new package 4.5 (12 h), story US-21, one RTM row added (FR-S12, US-21, 4.5); no other row changed.

## Backward check (work package to requirement or deliverable)

- Product packages with at least one RTM row: 2.2, 2.3, 3.1, 3.2, 4.1, 4.2, 4.3, 4.4, 4.5, 5.1, 5.2, 5.3, 6.1, 6.2, 6.3, 7.1, 8.1.
- Packages without an RTM row: 1.1, 1.2, 1.3, 2.1, 7.2, 8.2. They are project work: 1.1, 1.2, 1.3 for D7, 2.1 for D2 (CI), 7.2 for D5 (UML set and final report), 8.2 for D8 (hand-over package). Decision: accepted as project work, listed by deliverable id.
- Orphans among product packages: none. The Could features of the brief (shared question bank, admin screens, multimedia) were never given a package because they are exclusions of the scope statement.
- Codes in the RTM that do not exist in wbs.csv: none.

## Rows without a story

6 rows have an empty story_id: NFR-5, NFR-6, NFR-7, PR-1, PR-2, TR-1. All are non-functional, training or project requirements, as the lab allows; each has a work package and a test idea with a level.

## Status

All 48 rows are set to `approved`: the requirement exists in requirements.csv, the story exists in user-stories.md (or is empty by design) and the work package exists in wbs.csv. The self-check of the submission section prints OK.
