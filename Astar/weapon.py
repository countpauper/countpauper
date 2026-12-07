from arcade import load_texture, Sprite, resources as arcade_resources
from pyglet.math import Vec3, Mat3
from star_math import from_homogeneous 

class Ammo: 
    @classmethod 
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("projectiles", path.resolve())
        cls.texture = {
            "sabot":load_texture(":projectiles:sabot.png")
        }
    def __init__(self):
        self.name = "sabot"
        self.texture = Ammo.texture.get(self.name)
        self.speed = 150    # m/sec
        self.life = 5       # sec
        self.kinetic = 2    # hp/hit at 0 distance
        self.heat = 0       # hp/hit at 0 distance
        self.radius = 0     # m

class Projectile(Sprite):

    def __rotation_matrix(self):
        return Mat3().rotate(90 - self.angle)

    def __init__(self, ammo, pos, angle, velocity):
        self.ammo = ammo 
        super(Projectile, self).__init__(self.ammo.texture)
        self.position = pos
        self.angle = angle
        self.velocity = velocity + from_homogeneous(self.__rotation_matrix() @ 
                                                    Vec3(self.ammo.speed, 0, 1))
        self.life = self.ammo.life 
        
    def update(self, delta):
        self.life -= delta 
        if self.life <= 0:
            self.kill()


class Weapon:
    FUNCTION_FIRE1 = 1
    FUNCTION_FIRE2 = 2
    FUNCTION_FIRE3 = 3

    def __init__(self, name, rate, offset):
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
                return Ammo()
            else:
                self.cooldown = 0
        else:
            return None 
        
