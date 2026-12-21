from ammunition import Ammunition
from projectile import Projectile
from star_math import rotate 
from arcade import load_sound
from fader import Fader

class Design:
    def __init__(self, name=None, slot=0, ammo=None, **kwargs):
        self.name = name
        self.slot = slot 
        self.ammo = Ammunition(name=ammo, **kwargs)
        self._price = kwargs.get("price", 0)     # TODO pass, also heat for laser 
        self.rate = kwargs.get('rate', 1.0)        # Hz
        self.charge = kwargs.get('charge', 0.0)
        self.description = "Description TODO"
        self.sound = load_sound(f':sounds:{name}.wav') if name is not None else None
        
    def price(self):
        return self._price

    def award(self, player, amt):
        player.weapons[self.slot] = Weapon(self)
        return self.name

class Weapon:
    FUNCTION_FIRE1 = 16
    FUNCTION_FIRE2 = 17
    FUNCTION_FIRE3 = 18

    def __init__(self, design):
        self.design = design
        self.cooldown = self.design.charge       # sec
        self.triggered = False
        self.player = None

    def trigger(self):
        self.triggered = True 

    def release(self):
        self.triggered = False

    def fire(self, delta, ship):        
        self.cooldown -= delta 
        if self.cooldown <= 0:
            if self.triggered:
                self.cooldown += 1.0/self.design.rate
                assert self.cooldown > 0 # rate higher than update rate
                # Create a projectile 
                pos = ship.position
                self.player = Fader(self.design.sound, position=pos)  
                if offset:= ship.model.mount[self.design.slot]:
                    pos += rotate(offset, 90 - ship.angle)
                    return Projectile(self.design.ammo, pos, ship.angle, ship.velocity, ship)
                return self.design.ammo
            else:
                self.cooldown = self.design.charge
        else:
            return None 
