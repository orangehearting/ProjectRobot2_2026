# Sprint 1: show the digits 1, 2 and 3 on the LED matrix.
# Button A moves to the next digit, button B moves back.

from microbit import display, Image, button_a, button_b, sleep

DIGITS = ("1", "2", "3")
step = 0


def run():
    global step
    display.scroll("123", delay=70, wait=False)
    sleep(600)
    while True:
        display.show(DIGITS[step])
        if button_a.was_pressed():
            step = (step + 1) % len(DIGITS)
        elif button_b.was_pressed():
            step = (step - 1) % len(DIGITS)
        sleep(60)


if __name__ == "__main__":
    run()
