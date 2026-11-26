import time
from pyb import Pin, Timer

tim = Timer(4, freq=50)

ch1 = tim.channel(1, Timer.PWM, pin=Pin("P7"), pulse_width_percent=50)

while True:
    time.sleep_ms(1000)
