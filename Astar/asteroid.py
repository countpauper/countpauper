from arcade import Sprite, load_spritesheet, resources as arcade_resources
from arcade.types import Color
from pyglet.math import Vec2, Vec3, Mat3
import random
import math
from star_math import from_homogeneous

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
        # TODO: random material composition for density? 
        self.scale = random.gauss(1.0, 0.5)
        self.radius = self.texture.width * 0.5 * self.scale[0] # TODO more accurate graphics 

        # TODO: random discoloration in the low saturation colors, does it say something about loot? 
        self.rgb = Color(
            random.randrange(160, 255),
            224,
            random.randrange(224, 255)
        )
        direction = random.uniform(-180, 180)
        speed = math.sqrt(random.uniform(0,1000))
        self.velocity = from_homogeneous(Mat3().rotate(direction) @ Vec3(speed, 0, 1))

    def update(self, delta):
        pass

    def collision(self, sprites):
        return None
