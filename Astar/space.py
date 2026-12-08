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

    def update(self, delta):

        for sprite in self.sprites:
            sprite.update(delta)
            
        self.add_asteroids(500, get_window().current_camera.position)

        sprite_copy = list(self.sprites)
        while sprite_copy:
            sprite = sprite_copy.pop()
            if (collision:=sprite.collision(sprite_copy)) and (collision[1] < delta):
                bumpee = collision[0]

                sprite.hurt(bumpee.damage(bumpee.velocity-sprite.velocity))
                if bumpee.hurt(sprite.damage(bumpee.velocity-sprite.velocity)):
                    bumpee.explode(self)
                break
            else:
                # Sprite.update(delta_time=delta) this is dumb and uses velocity as per update frame. 
                # overridden sprites do not call super 
                dp = sprite.velocity * delta
                sprite.center_x += dp.x
                sprite.center_y += dp.y

global space
space = Space()

