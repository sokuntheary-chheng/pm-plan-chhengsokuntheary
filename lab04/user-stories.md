# User stories · Realtime Quiz platform

Version: v1.1 (v1.0 approved 2026-10-19, US-21 added by CR-001 on 2026-11-18)
Date: 2026-11-18
Author: Chheng Sokuntheary

Sources: [requirements.csv](requirements.csv), [scope-statement.md](scope-statement.md), [wbs.csv](wbs.csv), [lab01/project-charter.md](../lab01/project-charter.md), [lab03/sprint-1-backlog.csv](../lab03/sprint-1-backlog.csv)

21 stories (US-01 to US-21) in the order a user meets them: account, authoring, running a session, playing, results. Sizes of US-05 to US-08 add up to the 16 points that the sprint 1 backlog of Lab-03 gave to B-05 to B-07 (B-06 = US-06 + US-08 = 8 points). Real-time updates over WebSocket (FR-S5, NFR-1) are not a story of their own: they are the mechanism behind US-10, US-11 and US-16, so those stories cite them. The `WBS` field of every story is derived from the work package that owns each cited requirement (see [traceability-matrix.csv](traceability-matrix.csv)).

## US-01 · Register with a role

**As a** guest **I want** to register with my e-mail, a display name, a password and a role **so that** I can use the platform as a student or an instructor.

Priority: Must · Source: FR-A1, FR-A5 · Size: 3 · WBS: 2.3

```gherkin
Scenario: successful registration
  Given no account exists for "ana@itc.edu"
  When I register with a valid e-mail, a name, an 8+ character password and the role student
  Then I receive 201 Created and my role is STUDENT
    And the stored password is a hash, never the clear text

Scenario: duplicate e-mail
  Given an account exists for "ana@itc.edu"
  When I register again with the same e-mail
  Then I receive 400 problem+json with a field error on "email"
```

## US-02 · Log in and receive a token

**As a** registered user **I want** to log in with e-mail and password **so that** I get a token that opens my pages for 12 hours.

Priority: Must · Source: FR-A2 · Size: 5 · WBS: 2.3

```gherkin
Scenario: successful login
  Given I am registered as an instructor
  When I log in with the right password
  Then I receive 200 with a JWT whose expiry is 12 hours after now

Scenario: expired token
  Given my token was issued 12 hours and 1 minute ago
  When I call a protected API with it
  Then I receive 401 Unauthorized
```

## US-03 · Reach only the pages of my role

**As a** student **I want** the instructor pages to be closed to me **so that** nobody can edit quizzes or drive sessions by mistake or on purpose.

Priority: Must · Source: FR-A3 · Size: 3 · WBS: 2.3

```gherkin
Scenario: student blocked
  Given I am logged in as a student
  When I open the instructor quiz page
  Then I receive 403 Forbidden

Scenario: instructor allowed
  Given I am logged in as an instructor
  When I open the instructor quiz page
  Then I see the quiz list page with the button "New quiz"
```

## US-04 · Edit my profile

**As a** logged-in user **I want** to change my display name and my password **so that** the leaderboard shows the name I want and my account stays safe.

Priority: Must · Source: FR-A4 · Size: 2 · WBS: 2.3

```gherkin
Scenario: change display name
  Given I am logged in as "Ana"
  When I save the display name "Ana K."
  Then I receive 200 and the leaderboard shows "Ana K." in my next session

Scenario: weak new password
  Given I am logged in
  When I save a new password with 5 characters
  Then I receive 400 problem+json with a field error on "password"
```

## US-05 · Create a quiz

**As a** instructor **I want** to create a quiz with a title, a description and a visibility and see my quizzes **so that** I can prepare a session in advance.

Priority: Must · Source: FR-Q1, FR-Q5 · Size: 5 · WBS: 3.1, 3.2

```gherkin
Scenario: create quiz
  Given I am logged in as an instructor
  When I save a quiz with the title "Week 5 revision" and the visibility private
  Then the quiz appears in my quiz list with the visibility private

Scenario: other instructor's quiz
  Given a quiz belongs to another instructor
  When I list my quizzes
  Then the quiz is not in the list and opening its URL returns 404
```

## US-06 · Add a question with 2 to 6 options and a time limit

**As a** instructor **I want** to add a question with 2 to 6 options and a time limit of 5 to 300 seconds **so that** each question fits the pace of my class.

Priority: Must · Source: FR-Q3, FR-Q6 · Size: 5 · WBS: 3.1

```gherkin
Scenario: valid question
  Given I have an empty quiz
  When I add a question with 4 options, one correct, and a limit of 30 s
  Then the question is saved at position 1 with 4 options and 30 s

Scenario: only one option
  Given I have an empty quiz
  When I add a question with 1 option
  Then I receive 400 problem+json with a field error on "options"

Scenario: time limit out of range
  Given I have an empty quiz
  When I add a question with a limit of 301 s
  Then I receive 400 problem+json with a field error on "timeLimit"
```

## US-07 · Mark a question as multi-answer

**As a** instructor **I want** to mark a question as multi-answer with several correct options **so that** I can ask questions with more than one right choice.

Priority: Must · Source: FR-Q4 · Size: 3 · WBS: 3.1

```gherkin
Scenario: two correct options
  Given a question with 4 options
  When I mark options B and C as correct and save
  Then the question is saved as multi-answer with 2 correct options

Scenario: no correct option
  Given a question with 4 options
  When I save without any correct option
  Then I receive 400 problem+json with a field error on "correctOptions"
```

## US-08 · Reorder, edit and delete questions

**As a** instructor **I want** to move, edit and delete the questions of my quiz **so that** I can fix a quiz without rebuilding it.

Priority: Must · Source: FR-Q2 · Size: 3 · WBS: 3.2

```gherkin
Scenario: reorder
  Given a quiz with two questions
  When I move the second question to first place with the up button and reload the page
  Then the new order is shown after the reload

Scenario: delete question
  Given a quiz with two questions
  When I delete the first question and confirm
  Then the quiz has one question and the deleted question is not listed
```

## US-09 · Open a session with a join code

**As a** instructor **I want** to open a session on a quiz **so that** students can join with a short code.

Priority: Must · Source: FR-S1 · Size: 3 · WBS: 4.2

```gherkin
Scenario: code issued
  Given I own a quiz with at least one question
  When I open a session
  Then the session is in state LOBBY and shows a 6-character code that is unique among open sessions

Scenario: empty quiz
  Given I own a quiz without questions
  When I open a session
  Then I receive 400 problem+json with a field error on "quiz"
```

## US-10 · Join with the code and see the lobby

**As a** student **I want** to join with the 6-character code and see who is in the lobby **so that** I know I am in the right session before it starts.

Priority: Must · Source: FR-S3, FR-S5, NFR-1 · Size: 5 · WBS: 4.1, 4.4

```gherkin
Scenario: join
  Given an open session with the code "K7M2QX"
  When I enter the code and press Join
  Then the lobby lists my display name and the host sees it within 500 ms

Scenario: wrong code
  Given no session has the code "ZZZZZZ"
  When I enter "ZZZZZZ" and press Join
  Then I see the message "Session not found" and no lobby is shown
```

## US-11 · Drive the session as host

**As a** instructor **I want** to start the session, open the next question, close it and end the session **so that** I control the pace of the live quiz and the results are kept.

Priority: Must · Source: FR-S4, FR-S5, FR-S7, FR-S11, NFR-1 · Size: 8 · WBS: 4.1, 4.2

```gherkin
Scenario: start and open
  Given a session in LOBBY with 3 participants
  When I press Start
  Then every participant receives SESSION_STARTED and QUESTION_OPENED with a server deadline within 500 ms

Scenario: close by timer
  Given a question is open with a limit of 20 s
  When 20 s pass
  Then every client receives QUESTION_CLOSED and the answer buttons are disabled

Scenario: close by host
  Given a question is open
  When I press Close question
  Then every client receives QUESTION_CLOSED before the timer ends

Scenario: end session
  Given the last question is closed
  When I press End session
  Then every client receives SESSION_ENDED and the results are saved (visible in the past sessions list)

Scenario: late answer
  Given a question was closed 1 s ago
  When a student submits an answer
  Then the answer is rejected and no points are added
```

## US-12 · Run two sessions at the same time

**As a** instructor **I want** to open a second session while the first one runs **so that** two classes can play at the same time.

Priority: Must · Source: FR-S2, NFR-2 · Size: 5 · WBS: 4.2, 6.2

```gherkin
Scenario: two sessions
  Given session A is running
  When I open session B on another quiz
  Then B gets its own code and A keeps running without interruption

Scenario: events stay apart
  Given sessions A and B are running
  When the host of A closes a question
  Then only participants of A receive QUESTION_CLOSED
```

## US-13 · Remove a participant

**As a** instructor **I want** to remove a participant from my session **so that** a disruptive or wrong user can be taken out.

Priority: Must · Source: FR-S10 · Size: 2 · WBS: 4.4

```gherkin
Scenario: remove
  Given "Bob" is in the lobby
  When I press Remove next to "Bob"
  Then "Bob" disappears from the lobby list and his client receives a message "You were removed"

Scenario: removed user answers
  Given "Bob" was removed during a question
  When Bob submits an answer
  Then the answer is rejected with 403 and no score is recorded
```

## US-14 · Answer once while the question is open

**As a** student **I want** to answer once while the question is open and see a countdown **so that** my answer counts and I know how much time is left.

Priority: Must · Source: FR-S6, NFR-3, NFR-4 · Size: 5 · WBS: 4.2, 4.4

```gherkin
Scenario: first answer
  Given a question is open
  When I select an option and press Send
  Then I receive ANSWER_ACK within 300 ms and my buttons are locked

Scenario: second answer
  Given I already answered this question
  When I send another answer
  Then I receive 409 Conflict and my first answer is kept

Scenario: countdown drift
  Given a question is open with a limit of 30 s
  When I watch the countdown
  Then the client countdown differs from the server deadline by less than 200 ms
```

## US-15 · See my points by speed

**As a** student **I want** to see how many points I earned for each question **so that** I understand that a faster correct answer earns more.

Priority: Must · Source: FR-C1, FR-C2, FR-C3, FR-C4 · Size: 5 · WBS: 4.3

```gherkin
Scenario: fast and slow
  Given a question worth 1000 points with a limit of 20 s
  When Ana answers correctly after 5 s and Bob correctly after 15 s
  Then Ana gets 875 points and Bob gets 625 points in the RESULT event

Scenario: multi-answer partial
  Given a multi-answer question with correct options B and C
  When I select only B
  Then I get 0 points because the set differs

Scenario: no answer
  Given a question closed without my answer
  When the RESULT arrives
  Then my points for the question are 0
```

## US-16 · See the leaderboard with my rank

**As a** student **I want** to see the top 10 and my own rank after each question **so that** I know where I stand while the quiz runs.

Priority: Must · Source: FR-S8, FR-C4, NFR-1 · Size: 5 · WBS: 4.1, 4.3

```gherkin
Scenario: top 10 plus own rank
  Given 12 participants have scores
  When the host presses Show leaderboard
  Then every client receives LEADERBOARD with 10 rows and the own rank as an extra row within 500 ms

Scenario: tie
  Given two participants have 1500 points
  When the leaderboard is built
  Then the participant with the lower total response time ranks first
```

## US-17 · Reconnect and keep my score

**As a** student **I want** to reconnect after a dropped connection and keep my score **so that** a network glitch does not cost me the game.

Priority: Must · Source: FR-S9 · Size: 3 · WBS: 4.2

```gherkin
Scenario: reconnect
  Given I have 1200 points and the connection drops during question 3
  When I reload the page with the same login within 60 s
  Then I see question 3 with the remaining time and my score is still 1200

Scenario: session ended while away
  Given the session ended while I was offline
  When I reconnect
  Then I see the final result page and no question
```

## US-18 · Review past sessions

**As a** instructor **I want** to list my past sessions and open per-question and per-participant detail **so that** I can see how my class did.

Priority: Should · Source: FR-R1, FR-R2, FR-R3 · Size: 5 · WBS: 5.1

```gherkin
Scenario: list
  Given I hosted 3 finished sessions
  When I open "Past sessions"
  Then I see 3 rows with date, participant count and average score

Scenario: detail
  Given a finished session with 5 questions
  When I open its detail
  Then I see percent correct and average time for each of the 5 questions
```

## US-19 · Export results as CSV or PDF

**As a** instructor **I want** to download the results of a session as CSV or PDF **so that** I can keep or share the results outside the platform.

Priority: Should · Source: FR-R4, FR-R5 · Size: 5 · WBS: 5.2

```gherkin
Scenario: csv
  Given a finished session with 20 participants
  When I press Download CSV
  Then I receive a file with a header row and 20 data rows

Scenario: session still running
  Given a session is not finished
  When I press Download CSV
  Then I receive 409 Conflict with the message "Session not finished"
```

## US-20 · Be told when a session opens or ends

**As a** student **I want** to see a toast when a public session opens and a notice when mine ends **so that** I do not miss a session I can join.

Priority: Should · Source: FR-N1, FR-N2 · Size: 3 · WBS: 5.3

```gherkin
Scenario: session opens
  Given I am logged in on the home page
  When an instructor opens a public session
  Then I see a toast with the quiz title and a Join button

Scenario: private session
  Given an instructor opens a private session
  When I am on the home page
  Then I see no toast
```

## US-21 · Join a public session with a nickname

**As a** student without an account **I want** to join a public session with a nickname only **so that** I can take part without registering first.

Priority: Should · Source: FR-S12 · Size: 3 · WBS: 4.5

```gherkin
Scenario: nickname join
  Given a public session with the code "K7M2QX"
  When I enter the code and the nickname "Ana-T" without logging in
  Then the lobby lists "Ana-T" (marked guest) and I receive a limited token valid for this session only

Scenario: duplicate nickname
  Given "Ana-T" is already in the lobby
  When I enter the same nickname
  Then I see the message "Nickname taken" and 409 Conflict is returned

Scenario: private session
  Given a private session
  When I try to join with a nickname only
  Then I receive 403 and the message "Login required"
```

## INVEST check (three stories)

| Story | I (independent) | N (negotiable) | V (valuable) | E (estimable) | S (small) | T (testable) |
|-------|---|---|---|---|---|---|
| US-11 | Depends on US-09 (a session must exist) but can be built in the order start, next, close, end. | Which controls exist is negotiable; the events and the 500 ms limit are not. | The host keeps the class on the pace of the lesson. | 8 points, estimated by the team in planning poker; the realtime owner has built STOMP before. | Eight points is the largest story; split into start/next and close/end if more than five scenarios appear. | Five scenarios each name an event or a state and can be automated. |
| US-14 | Needs an open question (US-11) but not the scoring (US-15). | The look of the buttons is negotiable; one answer and the 300 ms ack are fixed. | Students see that the answer was counted. | 5 points, one endpoint, one event and one page. | Small enough for half a sprint. | ANSWER_ACK, 409 Conflict and the drift number are observable. |
| US-17 | Independent of the other play stories once a session exists. | How long the reconnect window is (60 s) can be negotiated. | A dropped phone connection does not ruin a game. | 3 points, session state is already stored on the server. | One scenario pair, fits one working day. | The score and the question after reload are visible. |

## Coverage

Every Must requirement id and the stories that cite it. NFR, training and project requirements have no story by nature (a story needs a user role); the first four NFR ids are still quoted as numbers inside the Then lines, and all of them are traced to a work package in [traceability-matrix.csv](traceability-matrix.csv).

| Must requirement | Stories | Gap? |
|------------------|---------|------|
| FR-A1 | US-01 | no |
| FR-A2 | US-02 | no |
| FR-A3 | US-03 | no |
| FR-A4 | US-04 | no |
| FR-A5 | US-01 | no |
| FR-C1 | US-15 | no |
| FR-C2 | US-15 | no |
| FR-C3 | US-15 | no |
| FR-C4 | US-15, US-16 | no |
| FR-Q1 | US-05 | no |
| FR-Q2 | US-08 | no |
| FR-Q3 | US-06 | no |
| FR-Q4 | US-07 | no |
| FR-Q5 | US-05 | no |
| FR-Q6 | US-06 | no |
| FR-S1 | US-09 | no |
| FR-S2 | US-12 | no |
| FR-S3 | US-10 | no |
| FR-S4 | US-11 | no |
| FR-S5 | US-10, US-11 | no |
| FR-S6 | US-14 | no |
| FR-S7 | US-11 | no |
| FR-S8 | US-16 | no |
| FR-S9 | US-17 | no |
| FR-S10 | US-13 | no |
| FR-S11 | US-11 | no |
| NFR-1 | US-10, US-11, US-16 | no |
| NFR-2 | US-12 | no |
| NFR-3 | US-14 | no |
| NFR-4 | US-14 | no |
| NFR-5 | - | no story by nature (traced to WBS) |
| NFR-6 | - | no story by nature (traced to WBS) |
| PR-1 | - | no story by nature (traced to WBS) |
| PR-2 | - | no story by nature (traced to WBS) |
| TR-1 | - | no story by nature (traced to WBS) |

Coverage: 26 Must FR ids, 26 cited by at least one story; 35 Must ids in total (9 NFR, training or project ids without a story).

### Gaps

- Must FR ids without a story: none. FR-S9 (reconnect keeps the score) and FR-S10 (host removes a participant), the two ids that are forgotten most often, are written as US-17 and US-13.
- Should ids without a story: FR-N1 and FR-N2 are covered by US-20; NFR-7 (responsive, WCAG AA) is checked inside the Then lines of every page story and in the manual demo on two devices, so no story is added.
- Decision for Could features of the brief (multimedia, shared question bank, admin role): no story now, they are exclusions of [scope-statement.md](scope-statement.md); anonymous joining was added by CR-001 as US-21 (see [change-requests/CR-001.md](change-requests/CR-001.md)).
