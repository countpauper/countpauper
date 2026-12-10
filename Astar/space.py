from asteroid import Asteroid
from arcade import Sprite, SpriteList, get_window
from star_math import rotate
import random
from pyglet.math import Vec2


class Space:
    asteroid_mass = 300000000000

    def __init__(self):
        self.sprites=SpriteList(use_spatial_hash=False)
        self.drawlist=[]

    def draw(self):
        for obj in self.drawlist:
            obj.draw()
        self.sprites.draw()

    def add(self, object):
        if isinstance(object, Sprite):
            self.sprites.append(object)
        elif hasattr(object, "draw"):
            self.drawlist.append(object)
        else:
            raise TypeError(f"Space object {object} is not drawable")

    def mass(self):
        return sum(s.mass() if hasattr(s, "mass") else 0 for s in self.sprites)

    def add_asteroids(self,  exclusion_range, center=Vec2(0,0)):
        add_mass = Space.asteroid_mass - self.mass()
        while add_mass > 0:
            distance = random.choice(range(exclusion_range, Asteroid.spawn_radius))
            angle = random.uniform(-180, 180)
            pos = center + rotate((distance, 0), angle)
            asteroid = Asteroid(pos, max(10.0, random.gauss(64.0, 32.0)))
            space.add(asteroid)
            add_mass -= asteroid.mass()

    def despawn_distant(self, object, radius):
        camera_distance = (get_window().current_camera.position - object.position).length()
        if  camera_distance > radius:
            object.kill()
            return True
        return False

    def collide(self, a, b, normal):
        rel_vel = a.velocity - b.velocity
          # TODO: If not destroyed, apply elastic dv mirrored across normal to both 
        elasticity = a.elasticity() * b.elasticity()
        inelastic = 1.0-elasticity * rel_vel.dot(normal)
        a_brittle = a.brittleness()/(a.brittleness()+b.brittleness())
        b_brittle = 1.0 - a_brittle 

        some_factor = 0.0005 

        if a.hurt(b.damage(a_brittle * inelastic* some_factor)):
            a.explode(self)
        else:
            pass # elastic 
        if b.hurt(a.damage(b_brittle * inelastic * some_factor)):
            b.explode(self)
        else:
            pass # TODO elastic b.velocity += dv 

    def update(self, delta):
        for sprite in self.sprites:
            sprite.update(delta)
            
        self.add_asteroids(500, get_window().current_camera.position)

        sprite_copy = list(self.sprites)
        while sprite_copy:
            sprite = sprite_copy.pop()
            if (collision:=sprite.collision(sprite_copy)) and (collision[1] < delta):
                # TODO compute collision normal: p0 + collision[1] * v1

                normal = sprite.position + sprite.velocity * collision[1] 
                normal -= collision[0].position + collision[0].velocity * collision[1] 
                self.collide(sprite, collision[0], normal.normalize())
                break
            else:
                # sprite.update(delta_time=delta) this is dumb and uses velocity sprites per update frame. 
                # overridden sprites do not call super 
                dp = sprite.velocity * delta
                sprite.center_x += dp.x
                sprite.center_y += dp.y

global space
space = Space()

