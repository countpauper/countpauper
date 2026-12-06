from arcade import load_texture 
import math

class Model:
    def __init__(self):
        self.texture = load_texture(":ships:basic.png")
        self.rotation_agility = 0.5                 # power curve exponent
        reference_rate = 2000 # pixels/sec 
        rotation_speed = 360.0                  # linear rotation speed soft cap (degrees per second)
        self.rotation_scalar = rotation_speed /  math.pow(reference_rate, self.rotation_agility)
        self.acceleration_agility = 0.5
        acceleration = 100                # soft cap acceleration in m/s^2
        self.acceleration_scalar = acceleration / math.pow(reference_rate, self.acceleration_agility)
        self.deceleration_agility = 0.5
        deceleration_speed = 200                # soft cap deceleration in m/s^2
        self.deceleration_scalar = deceleration_speed / math.pow(reference_rate, self.deceleration_agility)
        self.friction = 0.1                 # temporary until auto pilot brakes to hover 
        self.length = 32    # meter 

    def rotation(self, rate):
        if rate > 0:
            return self.rotation_scalar * math.pow(rate, self.rotation_agility)
        else:
            return -self.rotation_scalar * math.pow(-rate, self.rotation_agility)

    def thrust(self, rate):
        if rate > 0:
            return self.acceleration_scalar * math.pow(rate, self.acceleration_agility)
        else:
            return -self.deceleration_scalar * math.pow(-rate, self.deceleration_agility)

