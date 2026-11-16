# Entry point for the demo.  A cycles the mode, B starts the selected demo.
# Mode 1: digits on the matrix, mode 2: face to number, mode 3: hashed faces.

from microbit import display, Image, button_a, button_b, sleep
import sprint1_led_numbers
import sprint2_face_recognition
import sprint3_face_hash

DEMOS = (
    sprint1_led_numbers,
    sprint2_face_recognition,
    sprint3_face_hash,
)

mode = 0
display.scroll("P5", delay=70, wait=False)

while True:
    display.show(str(mode + 1))
    if button_a.was_pressed():
        mode = (mode + 1) % len(DEMOS)
        display.show(str(mode + 1))
    if button_b.was_pressed():
        display.show(Image.ARROW_E)
        sleep(150)
        DEMOS[mode].run()
        # run() only returns on error, so reset the board from there.
    sleep(80)
