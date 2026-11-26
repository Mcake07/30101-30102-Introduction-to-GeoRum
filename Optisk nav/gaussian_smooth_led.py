import time, math
from pyb import Pin, Timer

tim = Timer(4, freq=1000)
ch1 = tim.channel(1, Timer.PWM, pin=Pin('P7'), pulse_width_percent=50)

gamma = 0.14
beta = 0.5

smoothness_pts = 500

while True:
    for i in range(smoothness_pts):
        pwm_val = 100.0 * (math.exp (- (math.pow(((float(i)/smoothness_pts)-beta)/gamma,2.0))/2.0));
        ch1.pulse_width_percent(int(pwm_val))
        time.sleep_ms(50)
        print(int(pwm_val))
