from asteroid import Asteroid
from arcade import BasicSprite, SpriteList, get_window
from star_math import random_vector, first_collision
from composition import rock, mineral, metal
from parameter import ParamPopulation, ParamGauss
import random
from pyglet.math import Vec2    

class Space:
    asteroid_mass = 500000000000
    singleton = None 

    def __init__(self):
        Space.singleton = self
        self.sprites=SpriteList(use_spatial_hash=False)
        self.overlay=SpriteList(use_spatial_hash=False)
        self.drawlist=[]

    def draw(self):
        for obj in self.drawlist:
            obj.draw()
        self.sprites.draw()
        self.overlay.draw() 

    def add(self, body):
        if isinstance(body, BasicSprite):
            self.sprites.append(body)
        elif hasattr(body, "draw"):
            self.drawlist.append(body)
        else:
            raise TypeError(f"Space body {body} is not drawable")

    def remove(self, body):
        if isinstance(body, BasicSprite):
            self.sprites.remove(body)
        else:
            self.drawlist.remove(body)

    def add_overlay(self, overlay):
        self.overlay.append(overlay)

    def mass(self):
        return sum(s.mass() if hasattr(s, "mass") else 0 for s in self.sprites)

    def find_spawn(self, body, center, spawn_range):
        distance = random.choice(spawn_range)
        body.position = center + random_vector(distance)
        collision = first_collision(body, self.sprites, 1.0)
        return collision[0] is None

    belt=((0.8,rock),(0.1,mineral),(0.1,metal))

    def spawn_asteroids(self, spawn_range=range(Asteroid.max_radius + 50, Asteroid.spawn_radius[1]), center=Vec2(0,0)):
        add_mass = Space.asteroid_mass - self.mass()
        while add_mass > 0:
            asteroid = Asteroid(Vec2(0,0), ParamPopulation(*Space.belt), velocity=ParamGauss(25, 10))
            if self.find_spawn(asteroid, center, spawn_range):
                self.add(asteroid)
                add_mass -= asteroid.mass()

    def despawn_distant(self, body, radius):
        camera_distance = (get_window().current_camera.position - body.position).length()
        if  camera_distance > radius:
            body.kill()
            return True
        return False

    def collide(self, a, b, normal, delta):
        a.collide(b, self, normal, delta)
        b.collide(a, self, -normal, delta)

    def update(self, delta):
        remove_list=[]
        for sprite in list(self.sprites):
            sprite.update(delta)
        
        for drawing in self.drawlist:
            if not drawing.update(delta):
                remove_list.append(drawing)
        for item in remove_list:
            self.drawlist.remove(item)

        for sprite in list(self.overlay):
            sprite.update(delta)

        self.spawn_asteroids(range(*Asteroid.spawn_radius), get_window().current_camera.position)

        sprite_copy = list(self.sprites)
        while sprite_copy:
            sprite = sprite_copy.pop()
            target, t = sprite.collision(sprite_copy, delta)
            if target is None:
                # sprite.update(delta_time=delta) this is dumb and uses velocity sprites per update frame. 
                # overridden sprites do not call super 
                sprite.position += sprite.velocity * delta 
            else:
                sprite.position+=sprite.velocity * t
                normal = sprite.position 
                normal -= target.position + target.velocity * t 
                self.collide(sprite, target, normal.normalize(), delta - t)
                sprite.position+=sprite.velocity * (delta - t)


