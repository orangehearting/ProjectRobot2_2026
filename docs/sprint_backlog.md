# Sprint backlog

Owner: Wang Ziwen (product owner branch)
Sprint length: 2 / 3 / 2 days, matching the brief.

## Sprint 1 - display (2 days)

Goal: the matrix shows 1, 2 and 3 under button control.

| Task | Story | Estimate | Owner |
| --- | --- | --- | --- |
| Create repository and branch layout | - | 0.5 h | Wang |
| Check the matrix font for 1, 2, 3 | US-1 | 0.5 h | Wang |
| Write `sprint1_led_numbers.py` | US-1 | 2 h | Wang |
| Add scrolling start-up message | US-2 | 1 h | Wang |
| Test readability at 2 m and in daylight | US-1 | 0.5 h | Wang |

Done when: the digit can be changed with A and B for a full minute without a
reset, and the acceptance criteria in US-1 are checked on the real car.

## Sprint 2 - face to number (3 days)

Goal: a registered face produces its number, an unknown face produces a cross.

| Task | Story | Estimate | Owner |
| --- | --- | --- | --- |
| Confirm K210 output format with a serial terminal | US-4 | 1 h | Wang |
| Write the UART frame parser `k210.py` | US-4 | 3 h | Wang |
| Map ids 1-3 to digits | US-3 | 1 h | Wang |
| Handle -1 and -2 payloads | US-3 | 1 h | Wang |
| Idle timeout back to a neutral icon | US-3 | 1 h | Wang |
| Enrol three faces on the module | US-3 | 0.5 h | Wang |
| Test under warm and cool indoor light | US-3 | 1 h | Wang |

Done when: ten consecutive presentations of each enrolled face give the right
digit, and an unknown face is rejected ten times out of ten.

## Sprint 3 - hashing (2 days)

Goal: no raw id in the registry or in the log.

| Task | Story | Estimate | Owner |
| --- | --- | --- | --- |
| Write portable SHA-256 in `facehash.py` | US-6 | 3 h | Wang |
| Check digests against `hashlib` on a PC | US-6 | 1 h | Wang |
| Salt handling and registry | US-6 | 1 h | Wang |
| Fingerprint on the matrix | US-6 | 1 h | Wang |
| Access log over USB | US-7 | 1 h | Wang |
| Menu entry point `main.py` | US-8 | 0.5 h | Wang |

Done when: the registry source contains only digests, the log shows six to
twelve hex characters, and the same face gives the same fingerprint after a
power cycle.

## Risks carried between sprints

- The camera module is shared with the other team, so any hardware change has
  to be booked. We kept a spare micro:bit cable in the lab drawer.
- Face recognition is sensitive to backlight. The demo is scripted for the
  corridor, not the window side of the room.
