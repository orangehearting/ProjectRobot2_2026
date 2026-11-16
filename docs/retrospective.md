# Retrospective notes

Owner: Wang Ziwen (scrum master branch)

## Sprint 1 - 19 November

**Keep:** testing each digit on the real matrix instead of the simulator; the
simulator font is narrower than the real one and `1` looked off-centre.

**Change:** we wrote the start-up scroll before checking how long it takes.
`display.scroll` at the default speed took about four seconds, which is too
long when someone is waiting to press a button. Sprint 2 uses a faster delay
and `wait=False`.

**Numbers:** 5 tasks planned, 5 done. One task (readability at 2 m) moved from
day 1 to day 2 because the lab was locked in the morning.

## Sprint 2 - 22 November

**Keep:** using a serial terminal to watch the raw frames before writing the
parser. We found two things that the documentation does not mention: the
module sends `$08N-2#` roughly twice a second when the frame is empty, and a
module reset can cut a frame in half.

**Change:** the first parser searched for `$` and then for `#` without
remembering where the search started, so a stray `$` from the previous frame
made it return garbage. The current version searches backwards from the `#`
for the nearest `$` and drops anything before it.

**Problem we did not solve:** recognition drops when the window is behind the
visitor. We moved the demo to the corridor rather than tuning the camera,
because the deadline was closer than a firmware change.

**Numbers:** 7 tasks planned, 7 done, but the parser took about an hour longer
than estimated and the lighting test was shortened.

## Sprint 3 - 24 November

**Keep:** testing the hash on a PC first. Running `hashlib.sha256` next to our
implementation caught a bug in the padding step: we appended the length in
little-endian order, which is correct for MD5 and wrong for SHA-256.

**Change:** the salt was first typed into two files and one of them had a
different character, so verification failed for every face. It now lives in
one constant and the sprint 3 test checks the fingerprint before the demo
starts.

**Observation:** the matrix can only show a few characters, so the fingerprint
had to be shortened to eight hex characters. That is not a security problem
for a demo, but it should be said out loud in the report: the digest is 256
bits, the display is a label, not the stored value.

**Numbers:** 6 tasks planned, 6 done. The menu in `main.py` was added at the
end, which made the video easier to record.
