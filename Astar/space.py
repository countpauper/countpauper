from asteroid import Asteroid
from arcade import BasicSprite, SpriteList, get_window
from star_math import random_vector, first_collision
from composition import rock, mineral, metal, station
from parameter import ParamPopulation, ParamGauss
from pirate import Pirate, PirateFaction
import random
from pyglet.math import Vec2    

class Space:
    asteroid_mass = 500000000000

    def __init__(self):
        self.sprites=SpriteList(use_spatial_hash=False)
        self.overlay=SpriteList(use_spatial_hash=False)
        self.drawlist=[]
        self.pirates = PirateFaction()
        self.pirate_threat = 15.0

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

    def threat(self):
        return 0

    def find_spawn(self, body, center, spawn_range):
        distance = random.choice(spawn_range)
        body.position = center + random_vector(distance)
        collision = first_collision(body, self.sprites, 1.0)
        return collision[0] is None

    belt=((0.850,rock),(0.015,mineral),(0.125,metal), (0.010, station))

    def spawn_asteroids(self, spawn_range=range(Asteroid.max_radius + 50, Asteroid.spawn_radius[1]), center=Vec2(0,0)):
        add_mass = Space.asteroid_mass - self.mass()
        while add_mass > 0:
            asteroid = Asteroid(center, ParamPopulation(*Space.belt), velocity=ParamGauss(25, 10))
            if self.find_spawn(asteroid, center, spawn_range):
                self.add(asteroid)
                add_mass -= asteroid.mass()

    def spawn_pirates(self, wares, spawn_range=range(Pirate.max_radius + 500, Pirate.spawn_radius[1]), center=Vec2(0,0)):
        self.pirate_wares = wares
        self.pirates.spawn(self, self.pirate_threat, self.pirate_wares, spawn_range, center)

    def despawn_distant(self, body, radius):
        camera_distance = (get_window().current_camera.position - body.position).length()
        if  camera_distance > radius:
            body.kill()
            return True
        return False

    def find(self, filter):
        return [body for body in self.sprites if filter(body)] + [item for item in self.drawlist if filter(item)]
    
    def collide(self, a, b, hit_location, normal, delta):
        a.collide(b, self, hit_location, normal, delta)
        b.collide(a, self, hit_location, -normal, delta)

    def update(self, delta):
        remove_list=[]
        self.pirate_threat += Pirate.rate * delta
        self.pirates.update(self, delta)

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
        self.spawn_pirates(self.pirate_wares, range(*Pirate.spawn_radius), get_window().current_camera.position)
        self.collisions(delta)

    def collisions(self, delta):
        
        remaining = list(self.sprites) + [draw for draw in self.drawlist if hasattr(draw,'collide')]
        
        while remaining:
            body = remaining.pop()
            target, t = body.collision(remaining, delta)
            if target is None:
                body.move(delta)
            else:
                body_position = body.position + body.velocity * t
                body.move(t)
                target_position_at_collision = target.position + target.velocity * t
                vec = body_position - target_position_at_collision 
                normal = vec.normalize()
                location = target_position_at_collision + normal * target.radius
                self.collide(body, target, location, normal, delta - t)
                body.move(delta - t)


