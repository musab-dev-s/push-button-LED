from machine import Pin
import time

led = Pin(18, Pin.OUT)
button = Pin(4, Pin.IN, Pin.PULL_DOWN)

while True:
    if button.value() == 1:
        led.value(1)
    else:
        led.value(0)

    time.sleep(0.1)