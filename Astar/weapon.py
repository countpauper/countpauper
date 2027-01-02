from ammunition import Ammunition
from projectile import Projectile
from beam import Beam
from star_math import rotate 
from arcade import load_sound
from fader import Fader
import math

class Design:
    def __init__(self, name=None, slots=[0], ammo=None, **kwargs):
        self.name = name
        self.slots = slots 
        self.ammo = Ammunition(name=ammo, **kwargs)
        self._price = kwargs.get("price", 0)     # TODO pass, also heat for laser 
        self.rate = kwargs.get('rate', 1.0)        # Hz
        self.charge = kwargs.get('charge', 0.0)
        self.description = kwargs.get('description', '')
        self.sound = load_sound(f':sounds:{name}.wav') if name is not None else None
        
    def price(self):
        return self._price

    def ai_compatible(self):
        return self.ammo.speed > 0
    
    def award(self, ship, amt):
        for slot in self.slots:
            if current_weapon:=ship.weapons[slot]:
                ship.remove(current_weapon.design)    
            ship.weapons[slot] = Weapon(self, slot=slot)
        return f"Mounted {self.name}"
        
class Weapon:
    FUNCTION_FIRE1 = 16
    FUNCTION_FIRE2 = 17
    FUNCTION_FIRE3 = 18

    refund_fraction = 0.5

    def __init__(self, design, slot=0):
        self.slot = slot
        self.design = design
        self.cooldown = self.design.charge       # sec
        self.triggered = False
        self.player = None
        self.last_projectile = None 
        
    def sell_price(self):
        return int(self.design.price() * Weapon.refund_fraction)
    
    def trigger(self):
        self.triggered = True 

    def release(self):
        self.triggered = False
        if self.last_projectile:
            self.cooldown -= self.last_projectile.trigger_released()
            self.last_projectile = None 

    def fire(self, delta, ship):
        self.cooldown -= delta 
        if self.cooldown <= 0:
            if self.triggered:
                self.cooldown += 1.0/self.design.rate
                # Create a projectile 
                pos = ship.position
                if offset:= ship.model.mount[self.slot]:
                    self.player = Fader(self.design.sound, position=pos)  
                    pos += rotate(offset, 90 - ship.angle)
                    if self.design.ammo.speed == math.inf:
                        self.last_projectile = Beam(self.design.ammo, pos, ship.angle, ship)
                    else:
                        self.last_projectile = Projectile(self.design.ammo, pos, ship.angle, ship.velocity, ship)
                    return self.last_projectile
            else:
                self.cooldown = self.design.charge
        return None 

    def safe_range(self):
        return self.design.ammo.safe_range()