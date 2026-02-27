from sys import platform

ON_TIME = 4  # Second
OFF_TIME = 3  # Seconds
ON_TIME_RANDOMNESS = 1000  # Milliseconds

if platform != "linux":
    from machine import Pin
    # Delete one of these!
    relay_pin = Pin(2, Pin.OUT)  # M5Stack NanoC6 and M5Stack Atom
    # relay_pin = Pin(21, Pin.OUT)  # LilyGo Relay
else:
    class MockPin:
        def on(self):
            pass
        def off(self):
            pass
    relay_pin = MockPin()
