import sensor, time
from machine import LED

led = LED("LED_BLUE")

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time=2000)
clock = time.clock()


while(True):
    led.on()
    clock.tick()
    img = sensor.snapshot()
    print(clock.fps())
