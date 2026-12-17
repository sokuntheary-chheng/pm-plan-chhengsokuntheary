# WBS dictionary · Realtime Quiz platform

Version: v1.1 (v1.0 approved 2026-10-19; v1.1 after CR-001 on 2026-11-18)
Date: 2026-11-18
Author: Chheng Sokuntheary

Sources: [wbs.csv](wbs.csv), [wbs.mmd](wbs.mmd), [requirements.csv](requirements.csv), [scope-statement.md](scope-statement.md), [lab03/scrum-setup.md](../lab03/scrum-setup.md)

Five entries, as the lab asks: 2.1 (project work), 2.3, 4.2 (live session engine), 4.3 and 8.1 (project work). The acceptance criteria were written before the hours. Every other work package gets its entry before its sprint planning (rule of the scope management plan).

## 2.1 Repository, Maven build and CI pipeline

| Field | Value |
|-------|-------|
| Control account | 2 Platform foundation |
| Description | The Git repository, the Maven multi-profile build, Docker Compose for the application and PostgreSQL, and the GitHub Actions pipeline that builds, tests and measures coverage on every merge. It is project work: no end user sees it, but nothing else can be merged safely without it. |
| Deliverables | pom.xml, docker-compose.yml, .github/workflows/ci.yml, branch protection rule, README with build steps, CI badge |
| Requirements | none (project work for D2; the coverage rule NFR-5 is delivered by 6.1) |
| Acceptance criteria | A fresh clone passes `./mvnw verify` in under 10 minutes on the CI runner; the pipeline runs on 100 % of merge requests; a failing test blocks the merge (checked by the PM with one deliberately red branch). |
| Owner | QA-DevOps lead |
| Effort / cost | 8 h internal, 0 USD |
| Schedule | sprint 1 (weeks 4-5, 2026-10-20 to 2026-11-02); milestone: B-01 accepted at the sprint 1 review |
| Dependencies | predecessors: 1.1 (team and repository rights). successors: every other work package |
| Risks / notes | Spring Boot 4 examples are scarce (charter risk); the Docker image must run on the 2 vCPU / 2 GB VPS. Hours are 8 h only because the lecturer's skeleton template from the Software Engineering course is reused. |

## 2.3 Accounts and JWT security

| Field | Value |
|-------|-------|
| Control account | 2 Platform foundation |
| Description | Registration, login with a JWT of 12 hours, password hashing, role checks for instructor and student pages and profile editing. It protects every later work package. |
| Deliverables | AuthController, JwtService, SecurityConfig, ProfileController, login and register pages, Flyway migration V2 for the users table, unit and web slice tests |
| Requirements | FR-A1, FR-A2, FR-A3, FR-A4, FR-A5 |
| Acceptance criteria | Registration returns 201 and role STUDENT or INSTRUCTOR; a token older than 12 h returns 401; a student on an instructor URL gets 403; the stored password is a salted hash; 5 test classes pass in CI with at least 80 % line coverage of the package. |
| Owner | backend lead |
| Effort / cost | 28 h internal, 0 USD |
| Schedule | sprint 1 (weeks 4-5); milestone: B-02, B-03, B-04 accepted at the sprint 1 review |
| Dependencies | predecessors: 2.1, 2.2. successors: 3.1, 4.2, 5.1 |
| Risks / notes | Spring Security 7 differs from most tutorials. No refresh-token flow is built (12 h is enough for one lesson); a stolen token stays valid until it expires. |

## 4.2 Live session engine

| Field | Value |
|-------|-------|
| Control account | 4 Live sessions |
| Description | The server side of a live session: opening with a unique join code, the session state machine (LOBBY, QUESTION_OPEN, QUESTION_CLOSED, ENDED), the server-authoritative timer, one answer per participant, the late-answer rule, reconnect with the score kept and persisting the results on end. Several sessions run in one instance. |
| Deliverables | SessionService, SessionStateMachine, QuestionTimer, AnswerService, SessionStompController, SessionRepository, Flyway migration V4 (sessions, answers), STOMP events SESSION_STARTED, QUESTION_OPENED, ANSWER_ACK, QUESTION_CLOSED, SESSION_ENDED, and the lobby events that the lobby page of 4.4 displays (FR-S3: server in 4.2, page in 4.4) |
| Requirements | FR-S1, FR-S2, FR-S4, FR-S6, FR-S7, FR-S9, FR-S11, NFR-3 |
| Acceptance criteria | Code is unique among open sessions (1000 generated, 0 clashes); a second answer returns 409; an answer 1 s after the deadline is rejected; ANSWER_ACK arrives within 300 ms at p95; a reconnect within 60 s restores score and question; two parallel sessions never leak events; 8 test classes pass in CI. |
| Owner | realtime lead |
| Effort / cost | 40 h internal, 0 USD |
| Schedule | sprint 2 (weeks 6-7, 2026-11-03 to 2026-11-16); milestone: MVP checkpoint G2 on 2026-11-16 |
| Dependencies | predecessors: 2.3, 3.1, 4.1. successors: 4.3, 4.4, 5.1, 6.1 |
| Risks / notes | Race between a late answer and the closing of a question (charter risk): the server clock decides, tested with ConcurrencyTest. 40 h is the largest package of the project; split it if a sprint 2 estimate exceeds 48 h. |

## 4.3 Score calculation and leaderboard

| Field | Value |
|-------|-------|
| Control account | 4 Live sessions |
| Description | Score calculation by speed, scoring of single- and multi-answer questions, the tie rule and the leaderboard with the top 10 plus the own rank, sent as RESULT and LEADERBOARD events. |
| Deliverables | ScoringService, LeaderboardService, RESULT and LEADERBOARD event payloads, unit tests with the table of worked examples |
| Requirements | FR-C1, FR-C2, FR-C3, FR-C4, FR-S8 |
| Acceptance criteria | The worked example of US-15 gives 875 and 625 points; a multi-answer answer with a missing option gives 0; a tie ranks the lower total response time first; the leaderboard holds 10 rows plus the own rank; 100 % of the scoring branches are covered. |
| Owner | realtime lead |
| Effort / cost | 20 h internal, 0 USD |
| Schedule | sprint 2 (weeks 6-7); milestone: MVP checkpoint G2 on 2026-11-16 |
| Dependencies | predecessors: 4.2. successors: 4.4, 5.1 |
| Risks / notes | Rounding rule (half up) must match the user guide; wrong rounding changes the ranking only in ties. |

## 8.1 Pilot session with 50 students

| Field | Value |
|-------|-------|
| Control account | 8 Pilot and hand-over |
| Description | The pilot session in week 14: preparing 50 student accounts and the pilot quiz, a 45-minute instructor training, the live session itself with the team on stand-by, and the first-hour support. It is project work for D6. |
| Deliverables | 50 prepared accounts, pilot quiz, attendance list of the training, stand-by rota, pilot session log |
| Requirements | PR-1 |
| Acceptance criteria | At least 45 of the 50 invited students submit one answer; 0 blocking defects open during the session (judged by the Head of IT); the CSV export of the pilot is handed over the same day. |
| Owner | PM |
| Effort / cost | 24 h internal, 0 USD |
| Schedule | week 14 (2026-12-29 to 2027-01-04); milestone: G4 on 2027-01-04 |
| Dependencies | predecessors: 6.2, 6.3, 7.1. successors: 8.2, 1.3 |
| Risks / notes | Campus proxy blocking WebSocket on the day (SockJS fallback tested in 6.2); fewer than 45 students attend; VPS outage (assumption A4 of the scope statement). |

## 100 percent rule check

### (a) Effort: children add up to the branch

| Branch | Hours | Children (hours) | Effort | Scope (Must ids owned by the children) |
|--------|-------|------------------|--------|-----------------------------------------|
| 1 Project management | 54 | 1.1 (20) 1.2 (24) 1.3 (10) | = 54 | n/a (D7) |
| 2 Platform foundation | 44 | 2.1 (8) 2.2 (8) 2.3 (28) | = 44 | FR-A1, FR-A2, FR-A3, FR-A4, FR-A5, NFR-6 |
| 3 Quiz authoring | 40 | 3.1 (22) 3.2 (18) | = 40 | FR-Q1, FR-Q2, FR-Q3, FR-Q4, FR-Q5, FR-Q6 |
| 4 Live sessions | 116 | 4.1 (20) 4.2 (40) 4.3 (20) 4.4 (24) 4.5 (12) | = 116 | FR-C1, FR-C2, FR-C3, FR-C4, FR-S1, FR-S2, FR-S3, FR-S4, FR-S5, FR-S6, FR-S7, FR-S8, FR-S9, FR-S10, FR-S11, NFR-1, NFR-3, NFR-4 |
| 5 Analytics and export | 56 | 5.1 (24) 5.2 (20) 5.3 (12) | = 56 | n/a (D1; only Should ids FR-R1 to FR-R5, FR-N1, FR-N2) |
| 6 Quality and deployment | 124 | 6.1 (64) 6.2 (36) 6.3 (24) | = 124 | NFR-2, NFR-5, PR-2 |
| 7 Documentation | 52 | 7.1 (20) 7.2 (32) | = 52 | TR-1 |
| 8 Pilot and hand-over | 36 | 8.1 (24) 8.2 (12) | = 36 | PR-1 |

Project total: **522 h** across 23 work packages (baseline v1.0: 510 h in 22 packages; +12 h from CR-001). Capacity cap 560 h (Lab-02 recap): remaining management reserve 38 h (v1.0: 50 h, CR-001 took 12 h).

### (b) Scope: every Must id in exactly one work package

| Must id | Work package | Must id | Work package | Must id | Work package |
|---------|--------------|---------|--------------|---------|--------------|
| FR-A1 | 2.3 | FR-A2 | 2.3 | FR-A3 | 2.3 |
| FR-A4 | 2.3 | FR-A5 | 2.3 | FR-C1 | 4.3 |
| FR-C2 | 4.3 | FR-C3 | 4.3 | FR-C4 | 4.3 |
| FR-Q1 | 3.1 | FR-Q2 | 3.2 | FR-Q3 | 3.1 |
| FR-Q4 | 3.1 | FR-Q5 | 3.2 | FR-Q6 | 3.1 |
| FR-S1 | 4.2 | FR-S2 | 4.2 | FR-S3 | 4.4 |
| FR-S4 | 4.2 | FR-S5 | 4.1 | FR-S6 | 4.2 |
| FR-S7 | 4.2 | FR-S8 | 4.3 | FR-S9 | 4.2 |
| FR-S10 | 4.4 | FR-S11 | 4.2 | NFR-1 | 4.1 |
| NFR-2 | 6.2 | NFR-3 | 4.2 | NFR-4 | 4.4 |
| NFR-5 | 6.1 | NFR-6 | 2.2 | PR-1 | 8.1 |
| PR-2 | 6.3 | TR-1 | 7.1 |  |  |

Must ids with no work package: none · Ids in two packages: none · Must ids checked: 35.

Project work (no requirement id): 1.1, 1.2, 1.3 (D7), 2.1 (D2), 7.2 (D5), 8.2 (D8). Package 2.2 carries only NFR-6 and is infrastructure for every story.

Packages whose requirement id appears in two stories keep one owner package: FR-S3 is owned by 4.4 (lobby page and list) while the server side of the lobby is part of 4.2 (FR-S1, FR-S4); the same sentence is in the dictionary entry of 4.2.

