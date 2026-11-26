import sensor, time

#konfigurering af kamera
sensor.reset()
sensor.set_contrast(3)
sensor.set_gainceiling(16)
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QVGA)

sensor.set_hmirror(True)  # Spejlvend vandret
sensor.set_vflip(True)    # Vend lodret

clock = time.clock()


while (True):
    clock.tick()

    img = sensor.snapshot()

    print('FPS:', clock.fps())
