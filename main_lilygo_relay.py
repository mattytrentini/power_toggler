
from machine import Pin
import time

ON_TIME = 15  # Seconds
OFF_TIME = 5  # Seconds

relay = Pin(21, Pin.OUT)
relay.on()

while True:
    time.sleep(ON_TIME)
    relay.off()
    time.sleep(OFF_TIME)
    relay.on()
