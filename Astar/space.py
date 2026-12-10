from asteroid import Asteroid
from arcade import Sprite, SpriteList, get_window
from star_math import random_vector, bounce, first_collision
import math
import random
from pyglet.math import Vec2

# These are important constants for balance.
# They cause diminishing returns for factors in the collision
# This makes bumping into asteroids and other ships less destructive 
# While keeping bullets effective and scaleable 
velocity_power_scale = 0.9      # The effect of speed on the impact is (v*v)^velocity_power_scale
mass_power_scale = 0.4          # The effect of mass on the impact is m^mass_power_scale
kinetic_energy_scale = 0.5      # The effect of kinetic energy is further scalled as E^kinetic_energy_scale 

class Space:
    asteroid_mass = 300000000000

    def __init__(self):
        self.sprites=SpriteList(use_spatial_hash=False)
        self.drawlist=[]

    def draw(self):
        get_window().star_camera.use()
        for obj in self.drawlist:
            obj.draw()
        get_window().camera.use()        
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

    def spawn_asteroids(self,  exclusion_range, center=Vec2(0,0)):
        add_mass = Space.asteroid_mass - self.mass()
        while add_mass > 0:
            distance = random.choice(range(exclusion_range, Asteroid.spawn_radius))
            pos = center + random_vector(distance)
            asteroid = Asteroid(pos, max(10.0, random.gauss(64.0, 32.0)))
            collision = first_collision(asteroid, self.sprites, 1.0)
            if collision[0] is None:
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
        elasticity = a.elasticity() * b.elasticity()

        normal_speed = rel_vel.dot(normal)
        inelastic = 1.0-elasticity
        a_brittle = a.brittleness()/(a.brittleness()+b.brittleness())
        velocity_factor = inelastic * math.pow(normal_speed * normal_speed, velocity_power_scale)

        # The physical formula is energy = 1/2 * m * v^2.
        # For game balance the power scales are applied to m, to v^2 and to the finale energy 
        # And the relative brittleness between a and b is factored into the velocity factor 
        a_mass = a.mass()
        b_mass = b.mass()

        a_penetration = a_brittle * velocity_factor
        a_energy= 0.5 * math.pow(b_mass, mass_power_scale) * a_penetration 
        a_damage = math.pow(a_energy, kinetic_energy_scale)

        b_brittle = 1.0 - a_brittle 
        b_penetration = b_brittle * velocity_factor
        b_energy = 0.5 * math.pow(a_mass, mass_power_scale) * b_penetration
        b_damage = math.pow(b_energy, kinetic_energy_scale)
        # TODO: If not destroyed, apply elastic dv mirrored across normal to both 
        if a.hurt(a_damage):
            a.explode(self)
        else:
            a.velocity = bounce(a_mass, a.velocity, b_mass, b.velocity, normal, elasticity)

        if b.hurt(b_damage):
            b.explode(self)
        else:
            b.velocity = bounce(b_mass, b.velocity, a_mass, a.velocity, -normal, elasticity)

    def update(self, delta):
        for sprite in self.sprites:
            sprite.update(delta)
            
        self.spawn_asteroids(get_window().width+200, get_window().current_camera.position)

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
                self.collide(sprite, target, normal.normalize())
                sprite.position+=sprite.velocity * (delta - t)
global space
space = Space()

