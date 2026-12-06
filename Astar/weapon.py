from arcade import load_texture, Sprite
from pyglet.math import Vec3, Mat3
from star_math import from_homogeneous 

class Ammo: 
    def __init__(self):
        self.name = "sabot"
        self.texture = load_texture(":projectiles:sabot.png")
        self.speed = 150    # m/sec
        self.life = 5       # sec
        self.kinetic = 2    # hp/hit at 0 distance
        self.heat = 0       # hp/hit at 0 distance
        self.radius = 0     # m

class Projectile:
    def __init__(self, ammo, x, y, angle):
        self.ammo = ammo 
        self.sprite = Sprite(self.ammo.texture)
        self.sprite.center_x = x
        self.sprite.center_y = y
        self.sprite.angle = angle
        rot = Mat3().rotate(90 - angle)
        self.sprite.velocity = from_homogeneous(rot @ Vec3(self.ammo.speed, 0, 1))
        self.life = self.ammo.life 

class Weapon:   # TODO this is a basic gun. Others may have different timing (delay, sustained fire, different projectiles)
    FUNCTION_FIRE1 = 1
    FUNCTION_FIRE2 = 2
    FUNCTION_FIRE3 = 3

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
        
