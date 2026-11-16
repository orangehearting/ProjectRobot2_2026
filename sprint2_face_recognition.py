# Sprint 2: map a recognised face to a number on the LED matrix.
# The K210 does the recognition; the micro:bit only reads the UART frame.

from microbit import display, Image, sleep, running_time
from k210 import K210, parse_face

FACE_TO_NUMBER = {1: "1", 2: "2", 3: "3"}
IDLE_MS = 2500


def run():
    sensor = K210()
    display.scroll("FACE", delay=70, wait=False)
    sleep(500)

    last_digit = None
    last_seen = running_time()

    while True:
        frame = sensor.read_frame(50)

        if frame is None:
            if last_digit is not None and running_time() - last_seen > IDLE_MS:
                display.show(Image.HEART)
                last_digit = None
            continue

        code, payload = frame
        if code != "08":
            continue

        face_id = parse_face(payload)
        last_seen = running_time()

        if face_id in FACE_TO_NUMBER:
            digit = FACE_TO_NUMBER[face_id]
            if digit != last_digit:
                display.show(digit)
                last_digit = digit
        elif face_id == -1:
            display.show(Image.NO)
            last_digit = "?"
        elif face_id == -2:
            # Nothing in front of the camera: keep the last digit.
            pass


if __name__ == "__main__":
    run()
