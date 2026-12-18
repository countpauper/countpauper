from ammunition import Ammunition
from pyglet.math import Vec2

class Weapon:
    FUNCTION_FIRE1 = 1
    FUNCTION_FIRE2 = 2
    FUNCTION_FIRE3 = 3

    def __init__(self, name, slot, ammo=None, **kwargs):
        self.name = name
        self.slot = slot 
        self.ammo = Ammunition(name=ammo, **kwargs)
        self._price = kwargs.get("price", 0)     # TODO pass, also heat for laser 
        self.rate = kwargs.get('rate', 1.0)        # Hz
        self.cooldown = 0       # sec
        self.triggered = False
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
