from arcade import Sprite, load_spritesheet, resources as arcade_resources, get_window
from arcade.types import Color
import random
import math
from star_math import rotate
from pathlib import Path

def random_vector(size):
    direction = random.uniform(-180, 180)
    return rotate((size, 0), direction)

class Asteroid(Sprite):
    spawn_radius = 2000

    @classmethod
    def load_resources(cls, path):
       arcade_resources.add_resource_handle("asteroids", path.resolve())
       cls.sheet = load_spritesheet(":asteroids:asteroids.png")
       cls.textures = cls.sheet.get_texture_grid((128,128), columns=16, count=64)
    
    def __init__(self, pos, radius=100):
        super(Asteroid, self).__init__(random.choice(Asteroid.textures))
        self.position = pos
        self.angle = random.uniform(-180, 180)
        self.change_angle = random.uniform(-10, 10)
        # TODO: random material composition for density, color, loot
        self.density = 3000                         # kg/m^3
        margins = 4+4 # pixels where texture may exceed collision circle 
        scale = (radius*2) / (self.texture.width - margins)
        self.scale = scale
        self.radius = radius # TODO more accurate graphics 
 
        self.rgb = Color(
            random.randrange(160, 255),
            224,
            random.randrange(224, 255)
        )
        self.velocity = random_vector(math.sqrt(random.uniform(0,1000)))
        self.hitpoints = scale * 5000

    def volume(self):
        return (4 * math.pi * self.radius ** 3) /3

    def mass(self):
        return self.density * self.volume()

    def elasticity(self):
        return 0.3

    def brittleness(self):
        return 9
    
    def despawn_distant(self, radius):
        camera_distance = (get_window().current_camera.position - self.position).length()
        if  camera_distance > radius:
            self.kill()
            return True
        return False

    def update(self, delta):
        self.despawn_distant( Asteroid.spawn_radius )

    def collision(self, sprites):
        return None
    
    def damage(self, velocity):
        kinetic = self.mass() * velocity
        return kinetic, 0


    def hurt(self, *damage):
        self.hitpoints -= sum(damage)
        if self.hitpoints <= 0:
            self.kill()
            return True
        return False

    def explode(self, space):
        if self.radius>64:
            sizes = [0.5, 0.4, 0.3, 0.2]
        elif self.radius>32:
            sizes=[0.5, 0.3, 0.2]
        elif self.radius>15:
            sizes=[0.5, 0.4]
        else:
            sizes=[]
        for s in sizes:
            v=random_vector(random.uniform(1.0, self.radius * (1-s)))
            asteroid = Asteroid(self.position + v, self.radius * s)
            # TODO: explosion force applied to the mass of the new asteroids gives acceleration 
            # Total Force could be linear to the mass difference between the original and the fragments
            # TODO compute for the sizes what the % of remaining mass is
            asteroid.velocity = self.velocity + v
            asteroid.rgb = self.rgb
            space.add(asteroid)

Asteroid.load_resources(Path("assets/asteroids"))
