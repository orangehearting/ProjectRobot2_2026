# Sprint plan and ceremonies

Owner: Wang Ziwen (scrum master branch)

## Timeboxes

| Sprint | Dates | Length | Goal |
| --- | --- | --- | --- |
| 1 | 18 - 19 Nov | 2 days | digits on the matrix |
| 2 | 20 - 22 Nov | 3 days | face to number |
| 3 | 23 - 24 Nov | 2 days | hashed face data |

One sprint review and one retrospective at the end of each sprint, both
limited to fifteen minutes because the lab closes at 17:00.

## Ceremonies

- **Planning** (start of sprint, 20 min): pick stories from the backlog, break
  them into tasks no longer than three hours, agree the sprint goal.
- **Daily stand-up** (10 min, before the lab session): what was finished,
  what is next, what is blocking. Kept to three questions, no problem solving
  in the stand-up itself.
- **Review** (end of sprint): run the demo on the car, tick acceptance
  criteria, record anything that failed as a backlog item rather than patching
  it silently.
- **Retrospective** (after the review): one thing to keep, one to change.

## Definition of done

A task is done when

1. the code is pushed to the role branch,
2. it runs on the car, not only in the editor simulator,
3. the acceptance criteria of its user story have been checked by the person
   who did not write the code,
4. the README or the docstring explains anything non-obvious.

## Board

The task board is a single Excel sheet with one row per task and three columns
for status (todo / doing / done). The burndown chart is built from the same
sheet, with one line for the ideal burn and one for the actual remaining work.

## Working agreement

- Branch per role, never commit straight to `main`.
- Commit messages start with the sprint number, for example
  `S2: handle -1 and -2 frames`.
- Merge into `main` only after a smoke test on the car (boot + one face +
  one unknown face + camera reset).
- If a task is not finished by the end of the sprint it goes back to the
  backlog with a note. Nothing is carried silently.
