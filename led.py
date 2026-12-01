from gpiozero import LED
import time
led = LED(17)
while(True):
    led.on()
    print("on")
    time.sleep(5)
    led.off()
    print("off")
    time.sleep(5)