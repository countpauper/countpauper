from arcade import Sprite
from pyglet.math import Vec2, clamp
from star_math import first_collision, rotate, steer_to
import math 

class Projectile(Sprite):

    def __init__(self, ammo, pos, angle, velocity, owner):
        self.ammo = ammo 
        super(Projectile, self).__init__(self.ammo.texture)
        self.position = pos
        self.angle = angle
        self.velocity = velocity + rotate((self.ammo.speed,0), 90 - self.angle)
        self.life = self.ammo.life 
        self.hp = 1
        self.radius = 0
        self._owner = owner

    def update(self, delta):
        self.life -= delta 
        if self.life <= 0:
            self.kill()
        elif self.ammo.agility:
            target,_ = self.find_target()
            if target:
                da = steer_to(self.position, self.velocity, target.position)

                max_da = self.ammo.agility * delta
                rotate = clamp(da, -max_da, max_da)
                self.velocity = Vec2(*self.velocity).rotate(rotate)
                self.angle -= rotate * 180 / math.pi

    def find_target(self):
        target, nearest = None, math.inf
        for sprite in self.sprite_lists[0]:
            if sprite == self or sprite == self.owner() or sprite.owner() == self.owner():
                continue
            distance = (sprite.position - self.position).length_squared()
            if distance < nearest:
                target=sprite
                nearest=distance
        return target, nearest
    
    def owner(self):
        return self._owner

    def mass(self):
        return self.ammo.mass 

    def heat(self):
        return self.ammo.radius, self.ammo.heat
    
    def elasticity(self):
        return self.ammo.elasticity

    def brittleness(self):
        return self.ammo.brittleness

    def hurt(self, *damage):
        return True

    def destroy(self, who, space):
        self.kill()
        self.life = 0
        
    def collision(self, sprites, delta):
        return first_collision(self, sprites, delta)
