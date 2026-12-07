from arcade import Sprite, load_spritesheet, resources as arcade_resources, get_window
from arcade.types import Color
from pyglet.math import Vec2, Vec3, Mat3
import random
import math
from star_math import from_homogeneous
from space import Space

class Asteroid(Sprite):

    @classmethod
    def load_resources(cls, path):
       arcade_resources.add_resource_handle("asteroids", path.resolve())
       cls.sheet = load_spritesheet(":asteroids:asteroid_strip64.png")
       cls.textures = cls.sheet.get_texture_grid((128,128), columns=64, count=64)
    
    def __init__(self, xrange, yrange):
        # TODO: random texture
        super(Asteroid, self).__init__(random.choice(Asteroid.textures))
        self.position = Vec2(random.choice(xrange), random.choice(yrange))
        self.angle = random.uniform(-180, 180)
        self.change_angle = random.uniform(-10, 10)
        # TODO: random material composition for density, color, loot
        self.density = 3000                         # kg/m^3
        scale = random.gauss(1.0, 0.5)
        self.scale = scale
        self.radius = self.texture.width * 0.5 * scale # TODO more accurate graphics 
 
        self.rgb = Color(
            random.randrange(160, 255),
            224,
            random.randrange(224, 255)
        )
        direction = random.uniform(-180, 180)
        speed = math.sqrt(random.uniform(0,1000))
        self.velocity = from_homogeneous(Mat3().rotate(direction) @ Vec3(speed, 0, 1))
        self.hitpoints = scale * 10

    def volume(self):
        return (4 * math.pi * self.radius ** 3) /3

    def mass(self):
        return self.density * self.volume()

    def despawn_distant(self, radius):
        camera_distance = (get_window().current_camera.position - self.position).length()
        if  camera_distance > radius:
            self.kill()
            return True
        return False

    def update(self, delta):
        self.despawn_distant( Space.asteroid_radius)

    def collision(self, sprites):
        return None

    def hurt(self, kinetic, heat):
        self.hitpoints -= kinetic + heat 
        if self.hitpoints <= 0:
            self.kill()