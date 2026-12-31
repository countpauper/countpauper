from arcade import BasicSprite, SpriteList, load_spritesheet
from star_math import random_vector
import random
from parameter import RandomFloat, RandomInt, RandomStr
import math
from pyglet.math import Vec2 

class Particle(BasicSprite):

    def __init__(self, position, velocity, life, texture, scale=1.0):
        super().__init__(center_x = position[0],
                        center_y = position[1],
                        texture=texture,
                        scale=scale)
        self.velocity = velocity
        self.life = life 
        self.dalpha = 250 / self.life 
    
    def update(self, delta):
        self.life -= delta 
        if self.life<0:
            self.kill()
        else:
            self.alpha -= self.dalpha * delta
            self.position += self.velocity * delta 

class Particles(SpriteList):
    textures = dict()

    @classmethod
    def load_resources(cls):
        sheet = load_spritesheet(":textures:particles/Smoke45Frames.png") 
        cls.textures["smoke"] = sheet.get_texture_grid((256,256), 7 , count=45)
    
    def __init__(self, center, radius:RandomFloat, amount:RandomInt, size:RandomFloat, texture_sheet:RandomStr, velocity:RandomFloat, life):
        """Initialize particles. Center is a a Vec2, the rest"""
        super().__init__(use_spatial_hash=False)
        for _ in range(amount()):
            texture = random.choice(Particles.textures[texture_sheet()])
            direction=random_vector(1)
            self.append(Particle(position = center + direction * radius(),
                                 velocity = direction * velocity(),
                                 life=life,
                                 texture=texture,
                                 scale=size() / float(texture.width)))
        self.position = center
        self.velocity = Vec2(0,0)

    def update(self, delta):
        for particle in self:
            particle.update(delta)
        return len(self)>0

    def distance(self, position):
        return Vec2(*self.position).distance(position)

    def field_vector(self, ship):
        return Vec2(0,0)
    
    def collision(self, sprite, delta):
        return None, math.inf

    def move(self, delta):
        self.position += self.velocity * delta 

    def draw(self):
        super().draw()


