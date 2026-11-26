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

# Retning: skift til 1 hvis servoen drejer VÆK fra tagget
DIR_PAN = -1

servo_pan = Servo(1)  # P7
servo_tilt = Servo(2)  # P8


# Definér full range på servoerne. Tilt servoens fysiske begrænsning sættes med første parameter
print(servo_pan.calibration())
#servo_pan.calibration(480, 2490, 1500, 2490, 2200)
#print(servo_tilt.calibration())
#servo_tilt.calibration(1800, 2490, 1500, 2490, 2200)

pan_angle = 0.0   # egen float-vinkel: servo.angle() giver kun heltal
servo_pan.angle(pan_angle, 500)
servo_tilt.angle(0, 500)

pan_pid = PID(p=Kp, i=Ki, d=Kd, imax=90)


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
        # if abs(pan_error) <= 1:
        #    pan_error = 0
        pan_output = pan_pid.get_pid(pan_error, 1)

        # Opdater egen float-vinkel og begræns til -90..90
        pan_angle = pan_angle + DIR_PAN * pan_output
        pan_angle = max(-90, min(90, pan_angle))

        servo_pan.angle(round(pan_angle), 100)
        print("Time[ms]: %d, Error: %d, Output: %f, CurAng: %d, DesAng: %f" % (time.ticks_ms(), pan_error, pan_output, servo_pan.angle(), pan_angle))
        time.sleep_ms(100)  # Vent på at servoen er i position
