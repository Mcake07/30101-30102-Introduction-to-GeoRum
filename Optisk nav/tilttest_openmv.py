from pyb import Servo
import time

servo_tilt = Servo(2)  # P8
servo_tilt.calibration(1800, 2490, 1500, 2490, 2200)

# Hold kameraet FRI af bordet, og kig på hvilken vej det vipper.
# Tryk Stop (eller træk strøm) hvis den nærmer sig bordet eller en stopper.

def go(a):
    print("Tilt til", a)
    servo_tilt.angle(a, 1000)
    time.sleep_ms(1500)

go(60)
for a in range(55, 29, -5):   # 55, 50, ..., 30
    go(a)
for a in range(35, 91, 5):    # 35, 40, ..., 90
    go(a)
go(60)
print("Færdig")
