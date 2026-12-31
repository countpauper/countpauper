from arcade import Sprite, Texture, get_window
import math
from pyglet.math import Vec2
from star_math import bounce, first_collision, rotate, sigmoid, repulsion
from fader import Fader 

class Body(Sprite):
    # These are important constants for balance.
    # They cause diminishing returns for factors in the collision
    # This makes bumping into asteroids and other ships less destructive 
    # While keeping bullets effective and scaleable 
    velocity_power_scale = 0.9      # The effect of speed on the impact is (v*v)^velocity_power_scale
    mass_power_scale = 0.4          # The effect of mass on the impact is m^mass_power_scale
    kinetic_energy_scale = 0.5      # The effect of kinetic energy is further scalled as E^kinetic_energy_scale 

    def __init__(self, texture:Texture, position: Vec2, angle=0):
        super().__init__(path_or_texture=texture,
                         center_x = position[0],
                         center_y = position[1],
                         angle=angle)
        self.velocity = Vec2(0,0)
        self.position = position
        self.collision_sound = None 
        self.collision_player = Fader()
        self.radius = None 

    def collision(self, sprites, delta):
        if self.sprite_lists:
            return first_collision(self, sprites, delta)
        else:
            return None, math.inf

    def move(self, delta):
        self.position += self.velocity * delta 

    def despawn_distant(self, radius):
        camera_distance = (get_window().current_camera.position - self.position).length()
        if  camera_distance > radius:
            self.kill()
            return True
        return False

    def distance(self, position):
        return Vec2(*self.position).distance(position) - self.radius 
    
    def field_vector(self, ship):
        return repulsion(self.position, self.velocity, self.radius, ship.position, ship.velocity, ship.radius)


    def collide(self, against, space, hit_location, normal, delta):
        elasticity =  self.elasticity() * against.elasticity()
        a_mass = self.mass()
        b_mass = against.mass()
        
        kinetic = self.kinetic_damage(against, normal)
        heat = against.heat((against.position - hit_location).length(), delta)
        if self.hurt(against.owner(), kinetic, heat):
            self.destroy(against.owner(), space)
            return     
        self.velocity = bounce(a_mass, self.velocity, b_mass, against.velocity, normal, elasticity)
        self.play_collision_sound(kinetic)

    def play_collision_sound(self, impact):
        if impact<=0:
            return False
        if not self.collision_sound:
            return False
        if self.collision_player.is_playing():
            return False 
        
        self.collision_player = Fader(self.collision_sound, 
                                        volume = sigmoid(impact, 1000.0), 
                                        position = self.position)
        return True 
    
    def owner(self):
        return None 

    def elasticity(self):
        return 0

    def brittleness(self):
        return 0

    def mass(self):
        assert "Unimplemented"
        return 0

    def accelerate(self, g):
        self.velocity += rotate(g, 90 - self.angle)    

    def heat(self, distance, delta):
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
        if mass<=0:
            return 0.0
        penetration = brittle * velocity_factor
        energy= 0.5 * math.pow(mass, Body.mass_power_scale) * penetration 
        kinetic = math.pow(energy, Body.kinetic_energy_scale)
        return kinetic


