from arcade import Sprite, load_texture

class Model:
    def __init__(self):
        self.texture = load_texture(":ships:basic.png")
#        self.texture = load_texture(":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png")

class Ship:
    def __init__(self, model):
        self.model = model
        self.sprite = Sprite(self.model.texture)
        self.sprite.center_x = 128
        self.sprite.center_y = 128
        self.sprite.angle = 45.0
        
