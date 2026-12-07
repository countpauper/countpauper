from arcade import Sprite
from pyglet.math import Vec3, Mat3, Vec2
from star_math import from_homogeneous, collision, rotate

class Projectile(Sprite):

    def __init__(self, ammo, pos, angle, velocity):
        self.ammo = ammo 
        super(Projectile, self).__init__(self.ammo.texture)
        self.position = pos
        self.angle = angle
        self.velocity = velocity + rotate((self.ammo.speed,0), 90 - self.angle)
        self.life = self.ammo.life 
        self.radius = 0

    def update(self, delta):
        self.life -= delta 
        if self.life <= 0:
            self.kill()

    def damage(self, velocity):
        return self.ammo.kinetic, self.ammo.heat

    def hurt(self, damage):
        self.kill()
        return True

    def explode(self, space):
        self.life = 0
        
    def collision(self, sprites):
        nearest = None 
        for sprite in sprites: 
            if (radius:=sprite.radius) and sprite is not self:
                hit = collision(Vec2(*self.position), self.radius, self.velocity, 
                            Vec2(*sprite.position), radius, sprite.velocity)
                if hit is not None:
                    if nearest is None or hit < nearest[1]:
                        nearest = sprite, hit 
        if nearest is None:
            return None 
        else:
            return nearest
