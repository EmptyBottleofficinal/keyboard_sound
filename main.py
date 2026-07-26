from keyboard import is_pressed , read_event
from os import path
import playsound3

try:
    while True:
        key=str(read_event())
        key=key[14:key.find(' ')]

        if is_pressed(key):
            sound=path.abspath('sound.wav')
            playsound3.playsound(sound , block=False)
            while is_pressed(key)==True:
                pass
except:
    print("error")