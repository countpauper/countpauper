from ammunition import Ammunition
from pyglet.math import Vec2

class Weapon:
    FUNCTION_FIRE1 = 1
    FUNCTION_FIRE2 = 2
    FUNCTION_FIRE3 = 3

    def __init__(self, name, rate, ammo, speed, mass, heat, slot):
        self.name = name
        self.rate = rate        # Hz
        self.cooldown = 0       # sec
        self.triggered = False
        self.slot = slot 
        self._price = 10000     # TODO pass, also heat for laser 
        self.ammo = Ammunition(name=ammo, speed=speed, mass=mass, heat=heat)
        self.description = "Description TODO"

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
                return self.ammo
            else:
                self.cooldown = 0
        else:
            return None 
        
    def price(self):
        return self._price

    def award(self, player, amt):
        player.weapons[self.slot] = self
        return self.name
