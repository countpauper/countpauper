from arcade import Sprite, load_texture
import math

class Model:
    def __init__(self):
        self.texture = load_texture(":ships:basic.png")
        self.rotation_agility = 0.45                 # power curve exponent
        self.rotation_speed = 10                    # linear rotation speed component (degrees per .. something) 
        self.acceleration_curve = (0.0, 0.0, 1.0)   # g = av^2 + bv + c where v = current velocity
        self.decelearation_agility = (0.0, 0.0, -1.0)
        self.length = 32    # meter 

    def rotate(self, impulse_per_sec):
        if impulse_per_sec > 0:
            return self.rotation_speed * math.pow(impulse_per_sec, self.rotation_agility)
        else:
            return -self.rotation_speed * math.pow(-impulse_per_sec, self.rotation_agility)
        
class Ship:
    def __init__(self, model):
        self.model = model
        self.sprite = Sprite(self.model.texture)
        self.sprite.center_x = 0
        self.sprite.center_y = 0
        self.sprite.scale = model.length / self.sprite.texture.height


