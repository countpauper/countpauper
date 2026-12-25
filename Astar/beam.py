from pyglet.math import Vec2
from arcade import draw_line, color
import math
from star_math import first_collision, angle2rad


class Beam:
    speed = 299792458

    def __init__(self, ammo, pos, angle, owner):
        self.ammo = ammo 
        self.position = pos
        self.angle = angle
        self._owner = owner
        self.offset = (self.position - self._owner.position).rotate(-angle2rad(self._owner.angle))
        self.visible = False
        self.velocity = Vec2(Beam.speed, 0).rotate(angle2rad(self.angle))
        self.radius=0.0
        self.life = self.ammo.life 
        self.color = color.WHITE
        self.width = 3

    def update(self, delta):
        self.angle = self._owner.angle 
        self.position = self._owner.position + self.offset.rotate(angle2rad(self._owner.angle))
        self.velocity = Vec2(Beam.speed, 0).rotate(angle2rad(self.angle))
        self.life -= delta
        length = self.ammo.falloff * 5
        self.end = self.position + Vec2(length,0).rotate(angle2rad(self.angle))
        return self.life > 0
    
    def draw(self):
        draw_line(self.position.x, self.position.y, self.end.x, self.end.y, self.color, self.width)

    
    def owner(self):
        return self._owner

    def mass(self):
        return self.ammo.mass 

    def heat(self, distance, delta):
        falloff = distance / self.ammo.falloff
        heat = self.ammo.heat / 2.0**falloff 
        return heat * delta    # TODO distance to target and fall off

    def kinetic_damage(self, b, normal):
        return 0.0     # TODO assume energy/photon beam
    
    def elasticity(self):
        return 0.0

    def brittleness(self):
        return 0.0
    
    def hurt(self, *damage):
        return False

    def destroy(self, who, space):
        if self.sprite_lists:
            self.kill()
        self.life = 0

    def move(self, delta):
        pass

    def collision(self, sprites, delta):
        return first_collision(self, sprites, delta)

    def collide(self, against, space, hit_location, normal, delta):
        self.end = hit_location

    def trigger_released(self):
        remaining = self.life 
        self.life = 0
        return remaining 