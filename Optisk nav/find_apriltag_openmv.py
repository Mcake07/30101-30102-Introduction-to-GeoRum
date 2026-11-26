from pyb import Servo
from pid import PID

import sensor
#import image
import time
#import math

sensor.reset()

sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QQVGA)
# Setting VFLIP and HMIRROR, rotates the image 180
sensor.set_vflip(True)
sensor.set_hmirror(True)

sensor.skip_frames(time=2000)
#sensor.set_auto_gain(False)  # must turn this off to prevent image washout...

clock = time.clock()

# Sensor center
x0 = sensor.width()/2
y0 = sensor.height()/2

# PID konstanter. Skal justeres til
Kp = 0.1   # hævet fra 0.02 (outputtet var under 1 grad og blev afrundet væk)
Ki = 0.0
Kd = 0.0

# Retning: skift fortegn hvis servoen drejer VÆK fra tagget
DIR_PAN = -1
DIR_TILT = -1   # var 1 og løb nedad: fortegnet var sandsynligvis forkert

# Tilt er fysisk begrænset (min puls 1800 us => ca. 27 grader)
TILT_MIN = 30
TILT_MAX = 90
TILT_MAX_STEP = 3   # max grader tilt må ændre sig pr. loop (forhindrer spring)

servo_pan = Servo(1)  # P7
servo_tilt = Servo(2)  # P8


# Definér full range på servoerne. Tilt servoens fysiske begrænsning sættes med første parameter
print(servo_pan.calibration())
#servo_pan.calibration(480, 2490, 1500, 2490, 2200)
print(servo_tilt.calibration())
servo_tilt.calibration(1800, 2490, 1500, 2490, 2200)

pan_angle = 0.0    # egne float-vinkler: servo.angle() giver kun heltal
tilt_angle = 60.0  # midt i tilt-området (30..90)
servo_pan.angle(pan_angle, 500)
servo_tilt.angle(tilt_angle, 2000)   # langsom opstart, så den ikke springer
time.sleep_ms(2100)

pan_pid = PID(p=Kp, i=Ki, d=Kd, imax=90)
tilt_pid = PID(p=Kp, i=Ki, d=Kd, imax=90)


# Funktion for at finde det AprilTag med bedste fit
def find_best(tags):
    best_margin = 0.0
    best_tag = None
    for tag in tags:
        if tag.decision_margin > best_margin:
            best_tag = tag
            best_margin = tag.decision_margin
    return best_tag

servo_pos_x = 250 #Udfyld det der mangler
servo_pos_y = 0 #Udfyld det der mangler
dir_x = 1 #Direction of servo movement (Could be either 1 or -1)
dir_y = -1 #Direction of servo movememt (Could be either 1 or -1)

# Skriv parametrene ud
print("Parameters used: Kp=%f, Ki=%f, Kd=%f" % (Kp, Ki, Kd))

while True:
    clock.tick()
    img = sensor.snapshot()
    tags = img.find_apriltags()

    if tags:
        tag = find_best(tags)
        # img.draw_rectangle(tag.rect, color=(255, 0, 0))
        # img.draw_cross(tag.cx, tag.cy)  # , color=(0, 255, 0))
        img.draw_detection(tag, color1=(255, 0, 0), color2=(0, 255, 0))

        tag_x = tag.cx
        tag_y = tag.cy
        tag_prev_x = tag_x
        tag_prev_y = tag_y

        img.draw_line([int(x0), int(y0), int(tag_x), int(tag_y), int(tag_prev_x), int(tag_prev_y)], color=(255, 0, 0))

        diff_x = x0 - tag_x # Udfyld det der mangler
        diff_y = y0 - tag_y # Udfyld det der mangle

        mov_x = dir_x * diff_x #* xxx # Udfyld det der mangler
        mov_y = dir_y * diff_y #* xxx # Udfyld det der mangle

        servo_pos_x = mov_x + x0 #Udfyld det der mangler
        servo_pos_y = mov_y + y0 #Udfyld det der mangle

        pan_error = tag.cx - x0
        tilt_error = tag.cy - y0
        # if abs(pan_error) <= 1:
        #    pan_error = 0
        pan_output = pan_pid.get_pid(pan_error, 1)
        tilt_output = tilt_pid.get_pid(tilt_error, 1)

        # Opdater egne float-vinkler og begræns til servoernes område
        pan_angle = pan_angle + DIR_PAN * pan_output
        pan_angle = max(-90, min(90, pan_angle))
        tilt_step = DIR_TILT * tilt_output
        tilt_step = max(-TILT_MAX_STEP, min(TILT_MAX_STEP, tilt_step))
        tilt_angle = tilt_angle + tilt_step
        tilt_angle = max(TILT_MIN, min(TILT_MAX, tilt_angle))

        servo_pan.angle(round(pan_angle), 100)
        servo_tilt.angle(round(tilt_angle), 100)
        print("Time[ms]: %d, PanErr: %d, PanOut: %f, PanAng: %f, TiltErr: %d, TiltOut: %f, TiltAng: %f" % (time.ticks_ms(), pan_error, pan_output, pan_angle, tilt_error, tilt_output, tilt_angle))
        time.sleep_ms(100)  # Vent på at servoerne er i position
