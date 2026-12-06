from arcade import Sprite, load_texture
import math

def length(v):
    return math.sqrt(v[0]*v[0] + v[1]*v[1])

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
        self.friction = 0.1                 # friction in space from ehm ... dust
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
    
class Ship:
    def __init__(self, model):
        self.model = model
        self.sprite = Sprite(self.model.texture)
        self.sprite.center_x = 0
        self.sprite.center_y = 0
        self.sprite.scale = model.length / self.sprite.texture.height
        self.velocity  = (0,0)

    def rotate(self, degrees):
        self.sprite.turn_right(degrees)

    
    def accelerate(self, g):
        theta = (90-self.sprite.angle) * math.pi / 180.0
        dv = (math.cos(theta) * g[0] - math.sin(theta) * g[1],
                    math.sin(theta) * g[0] - math.cos(theta) * g[1])
        self.velocity = (self.velocity[0] + dv[0], self.velocity[1]+dv[1])
        print(f"Accelerate {length(g)}, velocity {length(self.velocity)}")

    def update(self, delta):
        self.velocity = (self.velocity[0] * (1.0-self.model.friction * delta),
                          self.velocity[1] * (1.0-self.model.friction * delta))
        self.sprite.center_x += self.velocity[0] * delta
        self.sprite.center_y += self.velocity[1] * delta 


