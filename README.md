# ProjectRobot2_2026

Coursework for Project Semester 5 (IoT): face recognition with a micro:bit car.
Student: Wang Ziwen (202483890021, SETU 20114324).

## What the car does

The car is a Yahboom Tiny:bit Pro chassis with a micro:bit V2 in the edge
connector and a K210 vision module in the front. The K210 does all the image
work and sends the result to the micro:bit over a two-wire UART link. The
micro:bit turns that result into something visible on the 5x5 matrix, and in
sprint 3 it also hashes the face id before anything is stored.

Three demos live in this repository:

| File | What it shows |
| --- | --- |
| `sprint1_led_numbers.py` | 1, 2 and 3 on the LED matrix, A/B to step through |
| `sprint2_face_recognition.py` | a registered face lights up its number |
| `sprint3_face_hash.py` | salted SHA-256 of the face id, short fingerprint on the matrix |

`main.py` puts the three demos behind a small menu: A changes the mode, B
starts it.

## Repository layout

```
ProjectRobot2_2026/
  main.py                     menu for the three demos
  k210.py                     UART frame parser
  facehash.py                 portable SHA-256 with salt
  sprint1_led_numbers.py
  sprint2_face_recognition.py
  sprint3_face_hash.py
  docs/
    user_stories.md           product backlog written as user stories
    sprint_backlog.md         sprint goals and task breakdown
    sprint_plan.md            ceremonies, timeboxes, definition of done
    retrospective.md          what went well, what was changed
  README.md
```

## Hardware and wiring

* micro:bit V2, inserted into the Tiny:bit Pro main board
* Yahboom K210 vision module (face detection and recognition firmware)
* Two DC motors with encoders, 2 x 18650 cells, front universal wheel
* UART crossover: K210 TX -> micro:bit P2, K210 RX -> micro:bit P1, GND common

The motor driver sits on the I2C bus (P19/P20), so P1 and P2 stay free for
the camera link. Baud rate is 115200, 8N1, no flow control.

## K210 serial protocol

Every message is `$` + two-digit function code + payload + `#`.

| Frame | Meaning |
| --- | --- |
| `$08Y01#` | face recognised, id 01 |
| `$08Y02#` | face recognised, id 02 |
| `$08N-1#` | face seen but not enrolled |
| `$08N-2#` | no face in the frame |
| `$141#` | face detected, identity not requested |

`k210.py` keeps a small receive buffer, so partial frames from a reset module
do not break the parser. Anything before the last `$` is dropped.

## Running it

1. Copy the files to the micro:bit with the online Python editor or `uflash`.
2. The K210 module must be flashed with the face recognition firmware and its
   enrolled faces must match ids 1 to 3.
3. Reset the board; the matrix scrolls `P5`, then shows the current mode.
4. Press B to start a demo. Sprint 3 prints its access log over USB, which is
   handy when recording the demo video.

The SHA-256 implementation in `facehash.py` is plain Python. It was checked
against `hashlib` on a PC; see the comments in the source.

## Branches

The assignment asks for one branch per role. All three were merged into `main`
and kept:

* `product-owner` - backlog, user stories, acceptance criteria
* `scrum-master` - sprint plan, ceremonies, retrospective
* `developer` - drivers, demos and hashing code

## Note on face data

The K210 never sends a picture. It sends an integer id, but an id is still
personal data, so sprint 3 does not store or print it: the registry keeps a
salted SHA-256 digest, and the matrix shows only the first few hex characters.
The salt is fixed here so that the demo is repeatable; a real product would
generate one per device and keep it out of the source tree.
