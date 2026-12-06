from arcade import Sprite, load_texture

class Model:
    def __init__(self):
        self.texture = load_texture(":ships:basic.png")
#        self.texture = load_texture(":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png")
        self.rotation_agility = 0.2                 # degrees per pixel of mouse movement
        self.acceleration_curve = (0.0, 0.0, 1.0)   # g = av^2 + bv + c where v = current velocity
        self.decelearation_agility = (0.0, 0.0, -1.0)
        self.length = 32    # meter 

class Ship:
    def __init__(self, model):
        self.model = model
        self.sprite = Sprite(self.model.texture)
        self.sprite.center_x = 0
        self.sprite.center_y = 0
        self.sprite.scale = model.length / self.sprite.texture.height


