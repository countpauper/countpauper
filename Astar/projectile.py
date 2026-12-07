from arcade import Sprite
from pyglet.math import Vec3, Mat3, Vec2
from star_math import from_homogeneous, collision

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
        self.radius = 0
        self.kinetic = ammo.kinetic
        self.heat = ammo.heat

    def update(self, delta):
        self.life -= delta 
        if self.life <= 0:
            self.kill()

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
