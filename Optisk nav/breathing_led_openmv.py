import time
from pyb import Pin, Timer

tim = Timer(4, freq=1000)

ch1 = tim.channel(1, Timer.PWM, pin=Pin('P7'), pulse_width_percent=50)

i = 1
d = 1

while True:
    time.sleep_ms(50)
    if(i == 0 or i== 100):
        d = -d
    i = i + d
    ch1.pulse_width_percent(i)
    print(i)
