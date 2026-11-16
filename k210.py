# Driver for the Yahboom K210 vision module on the Tiny:bit Pro car.
# The module talks over UART at 115200 baud and wraps every result in a
# frame that starts with '$' and ends with '#'.
#
# Frame layout:  $ + 2-digit function code + payload + #
# Examples:      $08Y01#   face 1 recognised
#                $08N-1#   face not enrolled
#                $08N-2#   no face in view
#                $141#     face detected, no identity

from microbit import uart, pin1, pin2, sleep, running_time

FACE_CODE = "08"
MASK_CODE = "07"
DIGIT_CODE = "11"

# K210 TX goes to micro:bit P2, K210 RX goes to micro:bit P1.
# The two boards share a ground, otherwise the line floats.
TX_PIN = pin1
RX_PIN = pin2

MAX_BUFFER = 32


class K210:
    def __init__(self, baudrate=115200):
        self.buffer = b""
        uart.init(baudrate=baudrate, bits=8, parity=None, stop=1,
                  tx=TX_PIN, rx=RX_PIN)

    def _pump(self):
        waiting = uart.any()
        if waiting:
            chunk = uart.read(waiting)
            if chunk:
                self.buffer += chunk
                # Throw away noise if the module is reset mid-frame.
                if len(self.buffer) > MAX_BUFFER:
                    self.buffer = self.buffer[-MAX_BUFFER:]

    def _extract(self):
        end = self.buffer.find(b"#")
        if end < 0:
            return None
        start = self.buffer.rfind(b"$", 0, end)
        if start < 0:
            self.buffer = self.buffer[end + 1:]
            return None
        raw = self.buffer[start + 1:end]
        self.buffer = self.buffer[end + 1:]
        if len(raw) < 2:
            return None
        try:
            code = raw[:2].decode()
            payload = raw[2:].decode()
        except UnicodeError:
            return None
        return code, payload

    def read_frame(self, wait_ms=0):
        """Return (code, payload) or None when nothing arrives in time."""
        start = running_time()
        while True:
            self._pump()
            frame = self._extract()
            if frame is not None:
                return frame
            if running_time() - start >= wait_ms:
                return None
            sleep(5)

    def read_face(self, wait_ms=50):
        """Block until a face frame arrives, then return the face id.

        1..3 are enrolled faces, -1 means unknown, -2 means empty frame.
        """
        while True:
            frame = self.read_frame(wait_ms)
            if frame is None:
                return None
            code, payload = frame
            if code == FACE_CODE:
                return parse_face(payload)


def parse_face(payload):
    """Split the payload 'Y01' / 'N-1' into a signed integer."""
    if not payload:
        return None
    flag = payload[0].upper()
    try:
        value = int(payload[1:])
    except ValueError:
        return None
    if flag == "Y" and value > 0:
        return value
    if flag == "N":
        return value if value < 0 else -1
    return None
