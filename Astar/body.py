from arcade import Sprite 
import math
from pyglet.math import Vec2
from explosion import Explosion
from star_math import bounce

class Body(Sprite):
    # These are important constants for balance.
    # They cause diminishing returns for factors in the collision
    # This makes bumping into asteroids and other ships less destructive 
    # While keeping bullets effective and scaleable 
    velocity_power_scale = 0.9      # The effect of speed on the impact is (v*v)^velocity_power_scale
    mass_power_scale = 0.4          # The effect of mass on the impact is m^mass_power_scale
    kinetic_energy_scale = 0.5      # The effect of kinetic energy is further scalled as E^kinetic_energy_scale 

    def __init__(self, texture, position, angle=0):
        super().__init__(path_or_texture=texture,
                         center_x = position[0],
                         center_y = position[1],
                         angle=angle)
        self.velocity = Vec2(0,0)

    def collide(self, against, space, normal, delta):
        elasticity =  self.elasticity() * against.elasticity()
        a_mass = self.mass()
        b_mass = against.mass()
        
        a_kinetic = self.kinetic_damage(against, normal)
        a_heat = against.heat(delta)
        if self.hurt(a_kinetic, a_heat):
            self.destroy(against.owner(), space)
        else:
            self.velocity = bounce(a_mass, self.velocity, b_mass, against.velocity, normal, elasticity)

    def owner(self):
        return None 

    def elasticity(self):
        return 0

    def brittleness(self):
        return 0

    def mass(self):
        assert "Unimplemented"

    def heat(self, delta):
        return 0

    def kinetic_damage(self, b, normal):
        rel_vel = self.velocity - b.velocity
        normal_speed = rel_vel.dot(normal)

        elasticity = self.elasticity() * b.elasticity()
        inelastic = 1.0-elasticity

        if own_brittleness := self.brittleness():
            brittle = own_brittleness/(own_brittleness + b.brittleness())
        else:
            return 0
        
        velocity_factor = inelastic * math.pow(normal_speed * normal_speed, Body.velocity_power_scale)

        # The physical formula is energy = 1/2 * m * v^2.
        # For game balance the power scales are applied to m, to v^2 and to the finale energy 
        # And the relative brittleness between a and b is factored into the velocity factor 
        mass = b.mass()

        penetration = brittle * velocity_factor
        energy= 0.5 * math.pow(mass, Body.mass_power_scale) * penetration 
        kinetic = math.pow(energy, Body.kinetic_energy_scale)
        return kinetic


