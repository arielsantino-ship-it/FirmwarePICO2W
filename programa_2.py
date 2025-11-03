# programa_2.py
# Versión 2.0 - LED a 3 Hz

from machine import Pin
import time

led = Pin("LED", Pin.OUT)

while True:
    led.toggle()
    time.sleep(1/6)  # 3 parpadeos por segundo
