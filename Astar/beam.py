from pyglet.math import Vec2
from renderer import Renderer
from pathlib import Path
from star_math import first_collision, angle2rad


class Beam:
    speed = 299792458
    renderer = Renderer()
    
    def __init__(self, ammo, pos, angle, owner):
        self.ammo = ammo 
        self.position = pos
        self.angle = angle
        self._owner = owner
        self.offset = (self.position - self._owner.position).rotate(-angle2rad(self._owner.angle))
        self.visible = False
        self.velocity = Vec2(Beam.speed, 0).rotate(angle2rad(self.angle))
        self.radius= 0.0
        self.life = self.ammo.life 

    def update(self, delta):
        self.angle = self._owner.angle 
        self.position = self._owner.position + self.offset.rotate(angle2rad(self._owner.angle))
        self.velocity = Vec2(Beam.speed, 0).rotate(angle2rad(self.angle))
        self.life -= delta
        length = self.ammo.falloff * 5
        self.end = self.position + Vec2(length,0).rotate(angle2rad(self.angle))
        return self.life > 0
    
    def draw(self):
        direction = self.end - self.position
        length = direction.length()
        if length == 0:
            return
        normal = Vec2(-direction.y, direction.x) * (self.ammo.width / (2 * length))
        end_color = self.ammo.color.replace(a=self.ammo.color.a * self.compute_falloff(length))

        Beam.renderer.draw_quad(self.ammo.texture, 
            Vec2(self.position.x + normal.x, self.position.y + normal.y), self.ammo.color,
            Vec2(self.position.x - normal.x, self.position.y - normal.y), self.ammo.color,
            Vec2(self.end.x - normal.x, self.end.y - normal.y), end_color,
            Vec2(self.end.x + normal.x, self.end.y + normal.y), end_color
        )

    def owner(self):
        return self._owner

    def mass(self):
        return self.ammo.mass 

    def compute_falloff(self, distance):
        falloff = distance / self.ammo.falloff
        return 1.0 / 2.0**falloff
    
    def heat(self, distance, delta):
        heat = self.ammo.heat * self.compute_falloff(distance)
        return heat * delta    # TODO distance to target and fall off

    def kinetic_damage(self, b, normal):
        return 0.0     # TODO assume energy/photon beam
    
    def elasticity(self):
        return 0.0

    def brittleness(self):
        return 0.0
    
    def hurt(self, who, *damage):
        return False

    def destroy(self, who, space):
        if self.sprite_lists:
            self.kill()
        self.life = 0

    def move(self, delta):
        pass

    def distance(self, position):
        # TODO from projection on line 
        return Vec2(*self.position).distance(position)

    def field_vector(self, ship):
        # TODO from projection on line, get out
        return Vec2(0,0)

    def collision(self, sprites, delta):
        return first_collision(self, sprites, delta)

    def collide(self, against, space, hit_location, normal, delta):
        self.end = hit_location

    def trigger_released(self):
        remaining = self.life 
        self.life = 0
        return remaining 