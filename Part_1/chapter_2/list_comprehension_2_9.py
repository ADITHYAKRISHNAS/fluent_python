class InvalidCommand(Exception):
    pass


class LED:
    def __init__(self, ident):
        self.ident = ident

    def set_brightness(self, ident, intensity):
        print(f"LED {ident}: brightness set to {intensity}")

    def set_color(self, ident, red, green, blue):
        print(f"LED {ident}: color set to RGB({red}, {green}, {blue})")


class Robot:
    def __init__(self):
        # Simulate a collection of LEDs
        self.leds = {
            1: LED(1),
            2: LED(2),
        }

    def beep(self, times, frequency):
        print(f"BEEP: {times} times at {frequency}Hz")

    def rotate_neck(self, angle):
        print(f"Neck rotated to {angle} degrees")

    def handle_command(self, message):
        match message:
            case ['BEEPER', frequency, times]:
                self.beep(times, frequency)

            case ['NECK', angle]:
                self.rotate_neck(angle)

            case ['LED', ident, intensity]:
                self.leds[ident].set_brightness(ident, intensity)

            case ['LED', ident, red, green, blue]:
                self.leds[ident].set_color(ident, red, green, blue)

            case _:
                raise InvalidCommand(message)



robot = Robot()

robot.handle_command(['BEEPER', 440, 3])
robot.handle_command(['NECK', 45])
robot.handle_command(['LED', 1, 80])
robot.handle_command(['LED', 2, 255, 0, 0])

# robot.handle_command(['FLY', 100])  # ❌ raises InvalidCommand
