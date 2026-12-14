from asteroid import Asteroid
from arcade import BasicSprite, SpriteList, get_window
from star_math import random_vector, bounce, first_collision
from composition import rock, mineral, metal
from parameter import ParamPopulation, ParamGauss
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

def kinetic_damage(a, b, normal):
    rel_vel = a.velocity - b.velocity
    normal_speed = rel_vel.dot(normal)

    elasticity = a.elasticity() * b.elasticity()
    inelastic = 1.0-elasticity

    brittle = a.brittleness()/(a.brittleness()+b.brittleness())
    velocity_factor = inelastic * math.pow(normal_speed * normal_speed, velocity_power_scale)

    # The physical formula is energy = 1/2 * m * v^2.
    # For game balance the power scales are applied to m, to v^2 and to the finale energy 
    # And the relative brittleness between a and b is factored into the velocity factor 
    mass = b.mass()

    penetration = brittle * velocity_factor
    energy= 0.5 * math.pow(mass, mass_power_scale) * penetration 
    kinetic = math.pow(energy, kinetic_energy_scale)
    return kinetic

def heat_damage(a, b, delta):
    if not hasattr(b, "heat"):
        return 0
    return b.heat * delta # TODO heat fall off from distance, while moving 

class Space:
    asteroid_mass = 300000000000

    def __init__(self):
        self.sprites=SpriteList(use_spatial_hash=False)
        self.overlay=SpriteList(use_spatial_hash=False)
        self.drawlist=[]

    def draw(self):
        for obj in self.drawlist:
            obj.draw()
        self.sprites.draw()
        self.overlay.draw() 

    def add(self, object):
        if isinstance(object, BasicSprite):
            self.sprites.append(object)
            if isinstance(object, Asteroid):
                print(f"Asteroid[{len(self.sprites)-1}] @ {object.position} {object.radius}m {object.mass()/1000}T ")
        elif hasattr(object, "draw"):
            self.drawlist.append(object)
        else:
            raise TypeError(f"Space object {object} is not drawable")

    def remove(self, object):
        if isinstance(object, BasicSprite):
            self.sprites.append(object)
        else:
            self.drawlist.remove(object)

    def add_overlay(self, object):
        self.overlay.append(object)

    def mass(self):
        return sum(s.mass() if hasattr(s, "mass") else 0 for s in self.sprites)

    belt=((0.8,rock),(0.1,mineral),(0.1,metal))

    def spawn_asteroids(self,  exclusion_range, center=Vec2(0,0)):
        add_mass = Space.asteroid_mass - self.mass()
        while add_mass > 0:
            distance = random.choice(range(exclusion_range, Asteroid.spawn_radius))
            pos = center + random_vector(distance)
            asteroid = Asteroid(pos, ParamPopulation(*Space.belt), velocity=ParamGauss(25, 10))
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

    def collide(self, a, b, normal, dt):
        elasticity =  a.elasticity() * b.elasticity()
        a_mass = a.mass()
        b_mass = b.mass()
        
        a_kinetic = kinetic_damage(a, b, normal)
        a_heat = heat_damage(a, b, dt)
        if a.hurt(a_kinetic, a_heat):
            a.destroy(b.owner(), self)
        else:
            a.velocity = bounce(a_mass, a.velocity, b_mass, b.velocity, normal, elasticity)

        b_kinetic = kinetic_damage(b, a, normal)
        b_heat = heat_damage(b, a, dt)
        if b.hurt(b_kinetic, b_heat):
            b.destroy(a.owner(), self)
        else:
            b.velocity = bounce(b_mass, b.velocity, a_mass, a.velocity, -normal, elasticity)

    def update(self, delta):
        for sprite in self.sprites:
            sprite.update(delta)
        for drawing in self.drawlist:
            if not drawing.update(delta):
                self.drawlist.remove(drawing)
        for sprite in self.overlay:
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
                self.collide(sprite, target, normal.normalize(), delta - t)
                sprite.position+=sprite.velocity * (delta - t)

global space
space = Space()

