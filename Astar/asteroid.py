from arcade import Sprite, load_spritesheet, resources as arcade_resources, get_window, create_text_sprite
from arcade.types import Color
from banner import Banner
from particles import Particles
from parameter import *
import random
import math
from star_math import first_collision,  random_vector
from pathlib import Path


class Composition:
    @classmethod
    def load_resources(cls, path):
       arcade_resources.add_resource_handle("asteroids", path.resolve())
       cls.sheet = load_spritesheet(":asteroids:asteroids.png")
       cls.textures = cls.sheet.get_texture_grid((128,128), columns=16, count=64)
    
    def __init__(self, shapes:RandomInt, color:RandomAny, minimum_size, size:RandomFloat, value, density, hitpoints, elasticity, brittleness):
        self.shapes = shapes        # random texture index
        self._color = color          # random tuple with RGB
        self.minimum_size = minimum_size  # minimum of random sizes and when shrinking debris
        self.size = size            # Random parameter in meter 
        self.value = value          # credits per kg 
        self.density = density      # kg/m3 
        self.hitpoints = hitpoints  # hitpoints per m of radius 
        self.elasticity = elasticity # fraction of kinetic energy maintained during collision [0..1]
        self.brittleness = brittleness # some relative factor determining damage during collision 
        self.debris = []            # record of chance, material, size asteroids and objects spawned on destruction
    
    def texture(self):
        return Composition.textures[self.shapes()]
    
    def radius(self):
        return max(self.minimum_size, self.size())

    def color(self):
        c = self._color()
        return Color(int(c[0]), int(c[1]), int(c[2]))
    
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
        super(Asteroid, self).__init__(composition.texture())
        self.position = pos
        self.angle = random.uniform(-180, 180)
        self.change_angle = random.uniform(-10, 10)

        self.composition = composition 
        self.set_radius(override.get('radius', composition.radius()))
        self.rgb = override.get('color', composition.color())
        self.velocity = override.get('velocity', random_vector(math.sqrt(random.uniform(0,1000))))

        print(f"Asteroid[{Asteroid.asteroids}] @{self.position} {self.radius}m {self.mass()/1000}T ")
        Asteroid.asteroids += 1

    def set_radius(self, radius):
        margins = 4+4 # pixels where texture may exceed collision circle 
        scale = (radius*2) / (self.texture.width - margins)
        self.scale = scale
        self.radius = radius 
        self.hitpoints = scale * self.composition.hitpoints

    def owner(self):
        return None

    def volume(self):
        return (4 * math.pi * self.radius ** 3) /3

    def mass(self):
        return self.composition.density * self.volume()

    def value(self):
        return int(self.mass() * self.composition.value)
      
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

    def hurt(self,*damage):
        self.hitpoints -= sum(damage)
        if self.hitpoints <= 0:
            return True
        return False

    def destroy(self, who, space):
        if self.sprite_lists:
            self.kill()
            self.explode(who, space)
            Asteroid.asteroids-=1
        else:
            pass

    def spawn_debris(self, siblings):
        debris, size = self.composition.random_debris()
        if debris is None:
            return None
        if isinstance(debris, Composition):
            asteroid = Asteroid(self.position, debris)
            for _ in range(10):
                vel = random_vector(random.uniform(1.0, self.radius * (1-size)))
                asteroid.set_radius(self.radius * size)
                if asteroid.radius < debris.minimum_size:
                    return None
                asteroid.position = self.position + vel
                asteroid.velocity = vel

                collision = first_collision(asteroid, siblings, 0.1)
                if collision[0] is None:
                    return asteroid
                size *= 0.9

            return None
        
    def explode(self, who, space):
        created = list()

        while (len(created)<5 and    
            sum(creation.radius for creation in created) < self.radius): 
            if asteroid := self.spawn_debris(created):
                created.append(asteroid)
                space.add(asteroid)                
            else:
                break
        space.add(Particles(
            center=self.position, 
            amount=ParamChoice(range(3,8)),
            size=ParamGauss(self.radius*0.75, 10), 
            texture_sheet=Param("smoke"), 
            velocity=ParamUniform(10,20), 
            life=5 ))

        if who and (value:=self.value()):
            space.add_overlay(Banner(self.position, f"₵{value}", 2.71828))
            who.pay(value)
        
        #print(f"Destruction of {self.radius} Created {created} and ₵{value}")

    rock = Composition(
        shapes = ParamChoice(range(0,16)),
        color=ParamLerp((160,255,225),(255,255,255)),
        minimum_size = 5.0, 
        size = ParamGauss(64.0, 32.0),
        value = 0,
        density = 3000,
        hitpoints = 5000,
        elasticity=0.3,
        brittleness=9)

    mineral = Composition(
        shapes = ParamChoice(range(16,32)),
        color= Param((255,255,255)),
        minimum_size = 10.0, 
        size = ParamGauss(32.0, 16.0),
        value = 0.000001,
        density = 2800,
        hitpoints = 8000,
        elasticity=0.4,
        brittleness=6)
 
    metal = Composition(
        shapes = ParamChoice(range(48,64)),
        color= Param((255,255,255)),
        minimum_size = 5.0, 
        size = ParamGauss(32.0, 16.0),
        value = 0,
        density = 7000,
        hitpoints = 10000,
        elasticity=0.5,
        brittleness=4)
 
    rock.debris=[
        (0.5, rock, (0.2,0.65)),
        (0.3, mineral, (0.3, 0.5)),
        (0.2, metal, (0.1, 0.4))
        # TODO dust 
        # TODO treasure 
        # TODO monster
    ]

    mineral.debris=[
        # TODO gems 
        # TODO rock 
        # TODO dust 
    ]

    metal.debris=[
        (0.5, rock, (0.3, 0.5)),
        (0.5, metal, (0.2, 0.4))
        # TODO high chance for treasure
        # TODO dust 
    ]

Composition.load_resources(Path("assets/asteroids"))
