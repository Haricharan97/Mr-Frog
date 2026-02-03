import time
import board
import digitalio
import usb_hid

from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_neopixel import NeoPixel


keyboard = Keyboard(usb_hid.devices)


macro_btn = digitalio.DigitalInOut(board.GP8)
macro_btn.direction = digitalio.Direction.INPUT
macro_btn.pull = digitalio.Pull.UP

layer_btn = digitalio.DigitalInOut(board.GP9)
layer_btn.direction = digitalio.Direction.INPUT
layer_btn.pull = digitalio.Pull.UP


pixels = NeoPixel(board.GP26, 2, brightness=0.3, auto_write=True)
pixels.fill((0, 0, 0))



layer = 0  
last_macro = True
last_layer = True



def set_layer_led():
    if layer == 0:
        pixels.fill((0, 0, 255))   
    else:
        pixels.fill((0, 255, 0))   
def send_macro():
    if layer == 0:
        keyboard.send(Keycode.CONTROL, Keycode.C)
    else:
        keyboard.send(Keycode.CONTROL, Keycode.V)



set_layer_led()

while True:
    macro_state = macro_btn.value
    layer_state = layer_btn.value


    if last_layer and not layer_state:
        layer = 1 - layer
        set_layer_led()
        time.sleep(0.2) 


    if last_macro and not macro_state:
        send_macro()
        time.sleep(0.2) 

    last_macro = macro_state
    last_layer = layer_state
