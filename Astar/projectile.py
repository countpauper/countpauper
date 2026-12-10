from arcade import Sprite
from pyglet.math import Vec2
from star_math import first_collision, rotate

class Projectile(Sprite):

    def __init__(self, ammo, pos, angle, velocity):
        self.ammo = ammo 
        super(Projectile, self).__init__(self.ammo.texture)
        self.position = pos
        self.angle = angle
        self.velocity = velocity + rotate((self.ammo.speed,0), 90 - self.angle)
        self.life = self.ammo.life 
        self.hp = 1
        self.radius = 0

    def update(self, delta):
        self.life -= delta 
        if self.life <= 0:
            self.kill()

    def mass(self):
        return self.ammo.mass 

    def elasticity(self):
        return self.ammo.elasticity

    def brittleness(self):
        return self.ammo.brittleness

    def damage(self, velocity):
        kinetic = self.mass() * velocity
        return kinetic, self.ammo.heat

    def hurt(self, *damage):
        self.kill()
        return True

    def explode(self, space):
        self.life = 0
        
    def collision(self, sprites):
        return first_collision(self, sprites)
