from machine import Pin
from time import sleep_ms

led = Pin("LED", Pin.OUT)

while True:
    led.toggle()
    sleep_ms(100)
