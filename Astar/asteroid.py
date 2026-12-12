from arcade import Sprite, load_spritesheet, resources as arcade_resources, get_window
from arcade.types import Color
import random
import math
from star_math import first_collision, overlap, random_vector
from pathlib import Path


class Composition:
    @classmethod
    def load_resources(cls, path):
       arcade_resources.add_resource_handle("asteroids", path.resolve())
       cls.sheet = load_spritesheet(":asteroids:asteroids.png")
       cls.textures = cls.sheet.get_texture_grid((128,128), columns=16, count=64)
    
    def __init__(self, shapes, colors, sizes, value, density, hitpoints, elasticity, brittleness):
        self.shapes = shapes        # set or range of texture indices
        self.colors = colors        # tuple of ranges for R, G, B
        self.sizes = sizes          # minimum, average, stddev  in meter 
        self.value = value          # credits per kg 
        self.density = density      # kg/m3 
        self.hitpoints = hitpoints  # hitpoints per m of radius 
        self.elasticity = elasticity # fraction of kinetic energy maintained during collision [0..1]
        self.brittleness = brittleness # some relative factor determining damage during collision 
        self.debris = []            # record of chance, material, size asteroids and objects spawned on destruction
    
    def random_texture(self):
        return Composition.textures[random.choice(self.shapes)]
    
    def random_radius(self):
        return max(self.sizes[0], random.gauss(self.sizes[1], self.sizes[2]))

    def random_color(self):
        return Color(
            random.choice(self.colors[0]),
            random.choice(self.colors[1]),
            random.choice(self.colors[2]),
        )
    def random_debris(self):
        chance = random.uniform(0.0, 1.0)
        for option in self.debris:
            if chance < option[0]:
                return option[1], random.uniform(option[2][0], option[2][1])
            chance -= option[0]
        return None,0

class Asteroid(Sprite):
    spawn_radius = 3000
    asteroids = 0

    def __init__(self, pos, composition, **override):
        super(Asteroid, self).__init__(composition.random_texture())
        self.position = pos
        self.angle = random.uniform(-180, 180)
        self.change_angle = random.uniform(-10, 10)
        # TODO: random material composition for density, color, loot
        margins = 4+4 # pixels where texture may exceed collision circle 
        radius = override.get('radius', composition.random_radius())

        scale = (radius*2) / (self.texture.width - margins)
        self.scale = scale
        self.radius = radius 
        self.rgb = override.get('color', composition.random_color())
        self.velocity = override.get('velocity', random_vector(math.sqrt(random.uniform(0,1000))))
        self.hitpoints = scale * override.get('hitpoints', composition.hitpoints)
        self.composition = composition 

        print(f"Asteroid[{Asteroid.asteroids}] @{self.position} {self.radius}m {self.mass()/1000}T ")
        Asteroid.asteroids += 1

    def volume(self):
        return (4 * math.pi * self.radius ** 3) /3

    def mass(self):
        return self.composition.density * self.volume()

    def elasticity(self):
        return self.composition.elasticity

    def brittleness(self):
        return self.composition.brittleness
    
    def despawn_distant(self, radius):
        camera_distance = (get_window().current_camera.position - self.position).length()
        if  camera_distance > radius:
            self.kill()
            return True
        return False

    def update(self, delta):
        self.despawn_distant( Asteroid.spawn_radius )

    def collision(self, sprites, dt):
        if self.sprite_lists:
            return first_collision(self, sprites, dt)
        else:
            return None, math.inf

    def hurt(self, *damage):
        self.hitpoints -= sum(damage)
        if self.hitpoints <= 0:
            self.destroy()
            return True
        return False

    def destroy(self):
        if self.sprite_lists:
            self.kill()
            Asteroid.asteroids-=1
        else:
            pass

    def explode(self, space):
        created = list()

        while (len(created)<5 and    
            sum(creation[1] for creation in created) < self.radius): 
            debris, size = self.composition.random_debris()
            if debris is None:
                created.append((None, 0))
            if isinstance(debris, Composition):
                radius = self.radius * size
                while True:
                    if radius < debris.sizes[0]:
                        pos = None  # Can't place it anymore, still count
                        break
                    vel = random_vector(random.uniform(1.0, self.radius * (1-size)))
                    pos = self.position + vel
                    if not overlap(pos, radius, created):
                        break
                    size *= 0.9
                    radius = self.radius * size

                if pos is None:
                    break
                created.append((pos, radius))
                asteroid = Asteroid(pos, debris, radius=radius, velocity=vel)
                # TODO: explosion force applied to the mass of the new asteroids gives acceleration 
                # Total Force could be linear to the mass difference between the original and the fragments
                space.add(asteroid)
        print(f"Destruction of {self.radius} Created {created}")

    rock = Composition(
        shapes = range(0,16),
        colors= (range(160,255), [255], range(224,255)),  # TODO: Maybe HSV with colorsys.hsv_to_rgb4
        sizes = (5, 64.0, 32.0),
        value = 0,
        density = 3000,
        hitpoints = 5000,
        elasticity=0.3,
        brittleness=9)

    mineral = Composition(
        shapes = range(16,32),
        colors= ([255], [255], [255]), 
        sizes = (10, 32.0, 16.0),
        value = 1000,
        density = 2800,
        hitpoints = 8000,
        elasticity=0.4,
        brittleness=6)
 
    metal = Composition(
        shapes = range(48,64),
        colors= ([255], [255], [255]), 
        sizes = (5, 32.0, 16.0),
        value = 0,
        density = 7000,
        hitpoints = 10000,
        elasticity=0.5,
        brittleness=4)
 
    rock.debris=[
        (0.5, rock, (0.2,0.5)),
        (0.3, mineral, (0.3, 0.4)),
        (0.2, metal, (0.1, 0.2))
        # TODO dust 
        # TODO treasure 
        # TODO monster
    ]

    mineral.debris=[
        # TODO gems 
        # TODO rock 
        # TODO dust 
    ]

    metal.debis=[
        (0.5, rock, (0.3, 0.5)),
        (0.5, metal, (0.2, 0.4))
        # TODO high chance for treasure
        # TODO dust 
    ]

Composition.load_resources(Path("assets/asteroids"))
