# Project scope statement · Realtime Quiz platform

Version: v1.1 (approved by the sponsor on 2026-11-18, after CR-001)
Date: 2026-11-18
Author: Chheng Sokuntheary

Sources: [lab01/project-charter.md](../lab01/project-charter.md), [lab02/constraints.md](../lab02/constraints.md), [lab03/tailoring-decision-record.md](../lab03/tailoring-decision-record.md), [requirements.csv](requirements.csv), [user-stories.md](user-stories.md), [wbs.csv](wbs.csv)

## Change history

| Version | Date | Change | Approved by |
| ------- | ---- | ------ | ----------- |
| v1.0-draft | 2026-10-14 | First draft written in Lab-04 task 2 | none |
| v1.0 | 2026-10-19 | Baseline approved at gate G1 (plan approved) | Head of IT |
| v1.1 | 2026-11-18 | CR-001 applied: anonymous joining with a nickname moves from the exclusions into scope (FR-S12, US-21, WBS 4.5, +12 h). CR-002 rejected: no change | Head of IT |

## 1. Product scope description

The Realtime Quiz platform is a web application of the institute on which instructors author multiple-choice quizzes and host live sessions, students join with a 6-character code and answer each question against a timer, and the platform persists every result for later review and export. Feedback, scores and the leaderboard reach every connected screen within one second of the event over WebSocket (the target is 500 ms at the 95th percentile). Three roles use it: the instructor who authors, hosts and exports, the student who joins and answers, and the guest who registers and logs in; since v1.1 a student may also join a public session with a nickname only. One server instance serves 20 concurrent sessions of 100 participants each. The product is built with Spring Boot (Web MVC, WebSocket with STOMP, Data JPA, Security), PostgreSQL with Flyway migrations and Bootstrap 5 pages with STOMP.js and SockJS, built with Maven, tested with JUnit and Mockito and deployed with Docker Compose on the Linode VPS at gicitc.com. The project ends with a pilot session with 50 students in week 14 (2026-12-29 to 2027-01-04). The detailed features are the stories of [user-stories.md](user-stories.md), not a list in this statement.

## 2. Project deliverables

| Id | Deliverable (noun) | Type |
| -- | ------------------ | ---- |
| D1 | Deployed application on the gicitc.com VPS (HTTPS) | product |
| D2 | Source repository with green CI (GitHub Actions) | product |
| D3 | Automated test suite with a JaCoCo coverage report | product |
| D4 | User guide for instructors and students | project |
| D5 | UML documentation set (11 diagrams) and final report | project |
| D6 | Pilot session with 50 students in week 14 | project |
| D7 | Project management plan with subsidiary plans | project |
| D8 | Runbook and hand-over package | project |

## 3. Acceptance criteria

| Deliverable | Criterion (measurable) | Judged by |
| ----------- | ---------------------- | --------- |
| D1 | `/actuator/health` returns UP over HTTPS on gicitc.com; 8 of 8 Must features accepted at the MVP demo in week 7; broadcast latency 500 ms or less at the 95th percentile with 100 simulated students (load test, week 13); 20 sessions x 100 participants (2000 WebSocket connections) on 2 vCPU and 2 GB RAM | Head of IT |
| D1 (responsive) | Option buttons stack below 576 px on Android Chrome and iOS Safari; contrast meets WCAG AA on the five main pages | Head of IT |
| D2 | CI is green on 100 % of merge requests of sprints 1 to 4 and on the release tag; a fresh clone passes `./mvnw verify` | Lecturer (PM) |
| D3 | Line coverage of at least 80 % on the service and real-time code in the JaCoCo report; every Must story has at least one automated test | Lecturer (PM) |
| D4 | A new instructor, using only the guide, creates a quiz of 5 questions and runs a session in 15 minutes or less (test with 2 people, week 12) | Head of IT |
| D5 | 11 UML diagrams present and consistent with the code (class names match); final report of 20 pages or fewer submitted in week 14 | Lecturer |
| D6 | At least 45 of 50 invited students submit one answer; 0 blocking defects during the session; CSV export of the pilot handed over the same day | Head of IT |
| D7 | Plan contains scope, schedule, cost, quality, risk, communication and change plans; updated at every gate G1 to G4 | Lecturer |
| D8 | A second team member redeploys the application on a clean VPS from the runbook in 60 minutes or less (rehearsal in week 13) | Head of IT |

## 4. Exclusions (out of scope for v1.1)

- Free-text and drag-and-drop question types (only multiple choice with 2 to 6 options)
- Native mobile apps (the responsive web pages are the mobile solution)
- Video conferencing or screen sharing
- Integration with an LMS such as Moodle or Canvas (the CSV export covers it)
- Scaling across several server nodes (single instance only)
- Chat during a session
- A question bank shared between quizzes, and multimedia (images, video links) in questions
- Admin role and user management screen (the PM prepares the 50 pilot accounts by script)
- Writing the quiz content (the instructors supply their own questions; the team supplies only one demo quiz and one pilot quiz)
- Training every lecturer (one 45-minute instructor session before the pilot)
- Integration with the grade book of the institute
- Removed from the exclusions by CR-001: anonymous joining with a nickname (now FR-S12, in scope for public sessions only)

## 5. Constraints

- **Time:** 14 weeks from 2026-09-29; the MVP demo is in week 7 (2026-11-16) and the pilot is fixed in week 14 (2026-12-29 to 2027-01-04). Time is the fixed side of the triangle (lab02/constraints.md).
- **Team:** 4 students at 10 h per week = 40 h per week and 560 h in total (Lab-02 recap), plus the lecturer as PM and sponsor's contact; the WBS total of 522 h leaves a reserve of 38 h.¹
- **Cash:** 200 USD cap (hosting 4 x 25 USD, domain 15, tools 60, reserve 25); spending beyond the 25 USD reserve needs the sponsor's written approval within 5 working days.
- **Technology:** Spring Boot, PostgreSQL with Flyway, Bootstrap 5 with STOMP.js and SockJS, Maven, Docker Compose, one Linode VPS (2 vCPU, 2 GB RAM).
- **Data protection:** names and results of students stay on the campus VPS and follow the retention rule of the data protection officer; a pilot data approval is required before week 14.
- **Quality floor:** 500 ms at the 95th percentile, 80 % coverage and green CI are never traded (lab02/constraints.md).

¹ The charter (section 5) says 490 h and 8 h per student per week; the Lab-02 recap supersedes it with 560 h and 10 h per week, as lab02/constraints.md already states. This statement uses the Lab-02 numbers.

## 6. Assumptions

- A1: The campus proxy forwards WebSocket traffic, or the SockJS fallback keeps live updates usable. [risk: both blocked, broadcast above 500 ms, objective O3 missed]
- A2: At least 45 of the 50 invited students have a phone or laptop with a browser and network on the pilot day. [risk: fewer than 45 answers, pilot criterion for D6 missed]
- A3: The Head of IT attends the sprint review every second Monday and decides a change request within 5 working days. [risk: late decisions delay a sprint or let scope drift]
- A4: The Linode VPS at gicitc.com is up during the pilot session and the sponsor provides it inside the 200 USD cap. [risk: outage during the pilot, or hosting cost above the cap]
- A5: The four students stay available 10 h per week for all 14 weeks. [risk: capacity below 560 h, sprint velocity falls below the 25 points of sprint 1]
- A6: Spring Boot 4 and Spring Security 7 documentation is good enough for the team to build the security and WebSocket packages in the estimated hours. [risk: estimates of 2.3 and 4.2 exceeded]

## Approval

| Role | Name | Signature | Date |
| ---- | ---- | --------- | ---- |
| Sponsor (Head of the IT department) | | | v1.1 on 2026-11-18 |
| Project manager | Tal Tongsreng | | v1.1 on 2026-11-18 |
| Prepared by | Chheng Sokuntheary | | 2026-11-18 |
