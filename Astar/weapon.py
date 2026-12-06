class Ammo: 
    def __init__(self):
        self.name = "bullet"
        self.texture = None # TODO 
        self.speed = 100 
        self.kinetic = 2
        self.heat = 0
        self.radius = 0

class Weapon:   # TODO this is a basic gun. Others may have different timing (delay, sustained fire, different projectiles)
    def __init__(self):
        self.name = "railgun"
        self.rate = 2.0         # Hz
        self.cooldown = None    # if a number, then firing 
    
    def trigger(self):
        self.cooldown = 0 

    def release(self):
        self.cooldown = None

    def fire(self, delta):
        if self.cooldown is None:
            return None
        
        self.cooldown -= delta 
        if self.cooldown <= 0: 
            self.cooldown += 1.0/self.rate  
            assert self.cooldown > 0 # rate higher than update rate 
            return Ammo()
        else:
            return None 
        
