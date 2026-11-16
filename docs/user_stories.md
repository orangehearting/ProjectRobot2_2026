# Product backlog

Owner: Wang Ziwen (product owner branch)
Last updated: 20 November 2026

Stories are written from the point of view of the people who will actually use
the car: the two of us during the demo, and a visitor who is asked to stand in
front of the camera. Points use the 1-2-3-5 scale. Priority is MoSCoW.

## Epic A - Numbers on the matrix

**US-1** (3 points, must)
As a demonstrator, I want the car to show 1, 2 and 3 on the LED matrix, so that
the audience can see the display working before any camera is involved.

Acceptance criteria
- Each digit fills the matrix and is readable from two metres away.
- Button A moves forward through the digits, button B moves back.
- The digit stays on screen without flicker.

**US-2** (2 points, should)
As a demonstrator, I want the car to greet with a short scrolling message, so
that the start of the demo is obvious.

Acceptance criteria
- The message scrolls once and does not repeat.
- Scrolling does not block button input for more than one second.

## Epic B - Face to number

**US-3** (5 points, must)
As a visitor, I want my face to be recognised and turned into my number, so that
the car reacts to me personally.

Acceptance criteria
- Face 1 shows `1`, face 2 shows `2`, face 3 shows `3`.
- An unregistered face shows a cross, not a random number.
- Removing the face does not leave a stale number on screen forever.

**US-4** (3 points, must)
As a developer, I want the serial link to recover from a partial frame, so that
a module reset in the middle of a message does not freeze the display.

Acceptance criteria
- Pulling the camera cable and plugging it back in recovers within 3 seconds.
- No exception is raised for frames shorter than two characters.

**US-5** (2, could)
As a visitor, I want the car to say something when it does not know me, so that
the rejection feels intentional.

## Epic C - Protecting face data

**US-6** (5 points, must)
As a privacy-conscious user, I want the stored face identifier to be hashed, so
that reading the source or the log does not reveal who was seen.

Acceptance criteria
- The registry holds a 64-character hex digest, never the bare id.
- The digest changes if the salt changes.
- The LED matrix shows at most eight hex characters.

**US-7** (2, should)
As a demonstrator, I want the access log on the USB console, so that the hash
can be shown on screen during the video.

**US-8** (2, could)
As a marker, I want a single entry point that runs all three demos, so that the
repository is easy to try.

## Out of scope

- Training new faces on the car. Enrolment stays on the K210 module.
- Network upload of the log.
- Battery monitoring.
