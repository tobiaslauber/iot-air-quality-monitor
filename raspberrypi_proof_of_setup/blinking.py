from gpiozero import LED
from time import sleep

led = LED(12)  # PWM

while True:
    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)