import time, math
from pyb import Pin, Timer
tim = Timer(4, freq=1000) # Frequency in Hz
# Generate a 1KHz square wave on TIM4 with 50% duty cycle on channel 1
ch1 = tim.channel(1, Timer.PWM, pin=Pin("P7"), pulse_width_percent=50)
smoothness_pts = 500 # larger value => slower change in brightness
while True:
    for i in range(smoothness_pts):
        pwm_val = 100.0*math.sqrt(1.0 - math.pow(abs((2.0*(float(i)/smoothness_pts))-1.0), 2.0))
        ch1.pulse_width_percent(int(pwm_val))
        print(int(pwm_val))
        time.sleep_ms(50)
