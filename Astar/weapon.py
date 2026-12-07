from ammunition import Ammunition
from pyglet.math import Vec2

class Weapon:
    FUNCTION_FIRE1 = 1
    FUNCTION_FIRE2 = 2
    FUNCTION_FIRE3 = 3

    def __init__(self, name, rate, offset=None):
        self.name = name
        self.rate = rate        # Hz
        self.cooldown = 0       # sec
        self.triggered = False
        self.offset = offset 

    def trigger(self):
        self.triggered = True 

    def release(self):
        self.triggered = False

    def fire(self, delta):        
        self.cooldown -= delta 
        if self.cooldown <= 0:
            if self.triggered: 
                self.cooldown += 1.0/self.rate
                assert self.cooldown > 0 # rate higher than update rate 
                return Ammunition(name="sabot", speed=1000)
            else:
                self.cooldown = 0
        else:
            return None 
        
