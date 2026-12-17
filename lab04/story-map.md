# Story map · Realtime Quiz platform

Version: v1.0 (workshop 2026-10-16, updated for US-21 on 2026-11-18)
Date: 2026-11-18
Author: Chheng Sokuntheary

Sources: [user-stories.md](user-stories.md), [wbs.csv](wbs.csv), [lab03/scrum-setup.md](../lab03/scrum-setup.md), [lab03/sprint-1-backlog.csv](../lab03/sprint-1-backlog.csv)

Workshop played alone in the roles of instructor, student and Head of IT, with the user stories of Task 1 as cards. The backbone has five user activities in narrative order. Every task carries a story id.

## Backbone and tasks

| Activity | Tasks (story ids) |
|----------|-------------------|
| Account | Register with a role (US-01); Log in and receive a token (US-02); Reach only the pages of my role (US-03); Edit my profile (US-04) |
| Author | Create a quiz (US-05); Add a question with 2 to 6 options and a time limit (US-06); Mark a question as multi-answer (US-07); Reorder, edit and delete questions (US-08) |
| Run | Open a session with a join code (US-09); Drive the session as host (US-11); Run two sessions at the same time (US-12); Remove a participant (US-13) |
| Play | Join with the code and see the lobby (US-10); Answer once while the question is open (US-14); See my points by speed (US-15); See the leaderboard with my rank (US-16); Reconnect and keep my score (US-17); Be told when a session opens or ends (US-20); Join a public session with a nickname (US-21) |
| Review | Review past sessions (US-18); Export results as CSV or PDF (US-19) |

## Release slices (rows = releases, columns = activities)

| Release | Account | Author | Run | Play | Review | Points |
|---------|---|---|---|---|---|---|
| R1 walking skeleton (demo 2026-11-09, week 6) | US-01, US-02, US-03 | US-05, US-06, US-07, US-08 | US-09, US-11* | US-10*, US-14, US-16* | - | 53 |
| R2 MVP checkpoint (G2, 2026-11-16, week 7) | US-04 | - | US-12, US-13 | US-15, US-17 | - | 17 |
| R3 pilot release (week 13, 2026-12-28) | - | - | - | US-20, US-21 | US-18, US-19 | 16 |

`*` = thin slice, the rest of the story is finished in R2 and counted in R1 (stories appear in exactly one cell; the points are the full size of the stories in their first release).

**Thin slices of R1**

- US-10* Join with the code and see the lobby: lobby shows the list of names only (no host remove button, that is US-13 in R2).
- US-11* Drive the session as host: start, next question and close only; end session and results saved are finished in R2 with the persistence tests.
- US-16* See the leaderboard with my rank: top 3 by number of correct answers, no own-rank row and no tie rule (R2 adds the top 10, the own rank and the tie rule with US-15).

## Walking skeleton (R1) end to end

An instructor registers (US-01) and logs in (US-02), creates a quiz (US-05) with one single-answer question (US-06), opens a session (US-09), a student joins with the code and sees the lobby (US-10*), the host starts, moves on and closes the question (US-11*), the student answers once (US-14) and the top 3 by correct answers is visible (US-16*). Every activity is touched a little: Account, Author, Run and Play are complete enough to be used; the Review column is intentionally empty in R1 because the results are only visible on the thin leaderboard; their persistence is the first R2 item.

Note on the calendar of Lab-03: sprint 1 (weeks 4-5) carried the accounts and authoring stories (B-01 to B-07 = US-01 to US-03 and US-05 to US-08); sprint 2 (weeks 6-7) carries the live-session stories. The first end-to-end demo is therefore the mid-sprint-2 demo on 2026-11-09 (week 6), and not the end of sprint 1 as in the generic lab text: a skeleton in sprint 1 would have needed a second 80 h of capacity. The authoring column is not cut thin because it was already built in sprint 1.

## Reconciliation (task, story, WBS code, release)

| Task (map cell) | Story | WBS code | Release | Note |
|-----------------|-------|----------|---------|------|
| Account: Register with a role | US-01 | 2.3 | R1 |  |
| Account: Log in and receive a token | US-02 | 2.3 | R1 |  |
| Account: Reach only the pages of my role | US-03 | 2.3 | R1 |  |
| Account: Edit my profile | US-04 | 2.3 | R2 |  |
| Author: Create a quiz | US-05 | 3.1, 3.2 | R1 |  |
| Author: Add a question with 2 to 6 options and a time limit | US-06 | 3.1 | R1 |  |
| Author: Mark a question as multi-answer | US-07 | 3.1 | R1 |  |
| Author: Reorder, edit and delete questions | US-08 | 3.2 | R1 |  |
| Run: Open a session with a join code | US-09 | 4.2 | R1 |  |
| Run: Drive the session as host | US-11 | 4.1, 4.2 | R1 | thin in R1 |
| Run: Run two sessions at the same time | US-12 | 4.2, 6.2 | R2 |  |
| Run: Remove a participant | US-13 | 4.4 | R2 |  |
| Play: Join with the code and see the lobby | US-10 | 4.1, 4.4 | R1 | thin in R1 |
| Play: Answer once while the question is open | US-14 | 4.2, 4.4 | R1 |  |
| Play: See my points by speed | US-15 | 4.3 | R2 |  |
| Play: See the leaderboard with my rank | US-16 | 4.1, 4.3 | R1 | thin in R1 |
| Play: Reconnect and keep my score | US-17 | 4.2 | R2 |  |
| Play: Be told when a session opens or ends | US-20 | 5.3 | R3 |  |
| Play: Join a public session with a nickname | US-21 | 4.5 | R3 | added by CR-001 |
| Review: Review past sessions | US-18 | 5.1 | R3 |  |
| Review: Export results as CSV or PDF | US-19 | 5.2 | R3 |  |

21 tasks, 21 stories, 12 work packages touched, 0 tasks without a work package, 17 Must stories each in exactly one release (R1: 12, R2: 5).

### Differences found and how they were resolved

- Product work packages touched by no task: 2.2. **2.2 Database schema and migrations** carries only NFR-6 and supports every story: documented as project work (infrastructure of D2), no task invented. Every other package of branches 2 to 5 is touched, including 5.3 (US-20) and 4.5 (US-21).
- Project work that does not appear on a story map, by design (no "As a system..." tasks): 1.1, 1.2, 1.3 (D7 project management), 2.1 (CI), 2.2 (schema), 6.1, 6.2, 6.3 (tests, load test, deployment), 7.1, 7.2 (documents) and 8.1, 8.2 (pilot).
- A task with no work package: none. Stories whose requirements are owned by two packages are listed with both codes (for example US-05 with 3.1 and 3.2).
- Added later: US-21 and package 4.5 by CR-001; it enters the map in R3 because sprint 3 is after the MVP.

