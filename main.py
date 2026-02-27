import asyncio
import random
import time

from config import relay_pin, ON_TIME, OFF_TIME, ON_TIME_RANDOMNESS

reset_count = 0

class Relay:
    def __init__(self, pin, timing, label: str = "R1"):
        self.pin = pin
        self.timing = timing
        self.off_count = 0
        self.label = label
        self.start = time.ticks_ms()
    
    def on(self):
        self.pin.on()
        self.start = time.ticks_ms()
        print(self.label + " on")

    def off(self):
        self.pin.off()
        self.off_count += 1
        elapsed = time.ticks_diff(time.ticks_ms(), self.start)
        print(self.label + f" off [reset #{self.off_count}, was on for {elapsed} ms]")

async def relay_loop(relay : Relay):
    relay.on()
    while True:
        randomness = random.randint(-ON_TIME_RANDOMNESS, ON_TIME_RANDOMNESS)
        await asyncio.sleep_ms((ON_TIME * 1000) + randomness)
        relay.off()
        await asyncio.sleep(OFF_TIME)
        relay.on()

async def time_log():
    elapsed_async_seconds = 0
    while True:
        await asyncio.sleep(1)
        elapsed_async_seconds += 1
        print(elapsed_async_seconds)



loop = asyncio.get_event_loop()

r = Relay(relay_pin, 1, "R1")
relay_loop_task = loop.create_task(relay_loop(r))
time_log_task = loop.create_task(time_log())

loop.run_forever()