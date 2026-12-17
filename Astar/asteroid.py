from arcade import Sprite, get_window
from composition import Composition
from banner import Banner
from particles import Particles
from parameter import *
import random
import math
from star_math import first_collision,  random_vector
from pathlib import Path

class Asteroid(Sprite):
    spawn_radius = 3000

    def __init__(self, pos, composition, velocity, radius=None, color=None):
        self.composition = composition() 
        super(Asteroid, self).__init__(self.composition.texture())
        self.position = pos
        self.angle = random.uniform(-180, 180)
        self.change_angle = random.uniform(-10, 10)

        self.set_radius(self.composition.radius() if radius is None else radius)
        self.rgb = self.composition.color() if color is None else color
        self.velocity = random_vector(velocity())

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

    def heat(self):
        return None, 0
      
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

    def collision(self, sprites, delta):
        if self.sprite_lists:
            return first_collision(self, sprites, delta)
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
        else:
            pass

    def spawn_debris(self, siblings):
        debris, size = self.composition.random_debris()
        if debris is None:
            return None
        if isinstance(debris, Composition):
            asteroid = Asteroid(self.position, Param(debris), velocity=Param(0.0), color=self.rgb)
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
        if dust := max(0, self.radius + sum(creation.radius for creation in created)):
            dust = 1+int(math.sqrt(dust))
            space.add(Particles(
                center=self.position, 
                radius= ParamUniform(0.0, self.radius/2),
                amount= Param(dust),
                size=ParamGauss(self.radius*0.75, 10), 
                texture_sheet=Param("smoke"), 
                velocity=ParamUniform(10,20), 
                life=5 ))

        if who and (loot:=self.composition.loot):
            msg = loot.award(who, self.mass())
            if msg:
                space.add_overlay(Banner(self.position, msg, 2.71828))
        else:
            msg = "nothing"
