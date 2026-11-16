# Sprint 3: never keep the raw face id.  What the robot stores and logs is a
# salted SHA-256 digest, and the LED matrix only shows a short fingerprint.
#
# The console output (print) goes over USB, so the access log can be recorded
# with any serial terminal while the car is running.

from microbit import display, Image, sleep, running_time
import facehash
from k210 import K210, parse_face

# A fixed salt is enough for a demo; a shipped product would generate a random
# one per device during production and keep it in a reserved flash page.
DEVICE_SALT = b"TB-P5-7F3A-Q2"

# id -> (label, digest).  The label is only used for the console log.
_REGISTRY = {}


def enroll(face_id, label):
    _REGISTRY[face_id] = (label, facehash.digest(face_id, DEVICE_SALT))


def verify(face_id):
    """Return the label when the digest matches the registry, else None."""
    entry = _REGISTRY.get(face_id)
    if entry is None:
        return None
    label, expected = entry
    if facehash.digest(face_id, DEVICE_SALT) == expected:
        return label
    return None


def _show_fingerprint(face_id):
    display.show(Image.YES)
    sleep(200)
    display.scroll(facehash.fingerprint(face_id, DEVICE_SALT, 8),
                   delay=75, wait=True)
    display.show("H")


def run():
    enroll(1, "Student A")
    enroll(2, "Student B")
    enroll(3, "Lab guest")

    print("--- face access log ---")
    print("salt length: {}".format(len(DEVICE_SALT)))
    for face_id in sorted(_REGISTRY):
        print("id {} -> {} ({})".format(face_id,
                                        facehash.fingerprint(face_id,
                                                             DEVICE_SALT, 12),
                                        _REGISTRY[face_id][0]))

    sensor = K210()
    display.scroll("HASH", delay=70, wait=False)
    sleep(500)

    last_id = None
    last_seen = running_time()
    denied = 0

    while True:
        frame = sensor.read_frame(50)

        if frame is None:
            if last_id is not None and running_time() - last_seen > 3000:
                display.show(Image.HEART)
                last_id = None
            continue

        code, payload = frame
        if code != "08":
            continue

        face_id = parse_face(payload)
        last_seen = running_time()

        if face_id in (None, -2):
            continue
        if face_id == -1:
            denied += 1
            display.show(Image.NO)
            print("unknown face, rejected ({} total)".format(denied))
            last_id = None
            continue

        label = verify(face_id)
        if label:
            print("match: {} -> {}".format(label,
                                           facehash.fingerprint(face_id,
                                                                DEVICE_SALT, 12)))
            _show_fingerprint(face_id)
            last_id = face_id
        else:
            denied += 1
            display.show(Image.NO)
            print("id {} not in registry".format(face_id))


if __name__ == "__main__":
    run()
