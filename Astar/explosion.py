from arcade import Sprite, load_spritesheet, resources as arcade_resources, TextureAnimation, TextureKeyframe
from star_math import first_collision
from pyglet.math import Vec2
import random
from pathlib import Path

class Explosion(Sprite):
    texture_sheets=dict()

    @classmethod
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("particles", path.resolve())

        colors = ["White", "Cyan"]
        for color in colors: 
            sheet = load_spritesheet(f":particles:StarOut{color}.png")
            cls.texture_sheets[color.lower()] = sheet.get_texture_grid((192,192), columns=5, count=40)
                                                      
    # radius of (bright) pixels in center of texture
    frame_radius=[ 0, 1, 2, 3, 5,
                   6, 9,11,14,16,
                  20,23,25,27,30,
                  33,36,39,41,43,
                  49,49,50,51,52,
                  53,55,55,54,51,
                  48,44,40,37,30,
                  24,20,13,10, 0]
    def __init__(self, pos, radius, owner, heat= 10000, duration = 1.0, color="white"):
        super(Explosion, self).__init__(center_x = pos[0],
                                        center_y = pos[1],
                                        angle=random.uniform(-180,180))
        self.textures = Explosion.texture_sheets[color]
        self.animation = TextureAnimation(
            [TextureKeyframe(texture, int(duration * 1000 / len(self.textures))) for texture in self.textures])
        self.life = 0.0
        scale = radius / max(Explosion.frame_radius)
        self.scale = scale
        self.radius = Explosion.frame_radius[0] * scale 
        self.set_texture(0)
        self.velocity = Vec2(0, 0)
        self._heat = heat 
        self._owner = owner
        
    def update(self, delta):
        self.life+=delta
        if self.life > self.animation.duration_seconds:
            self.kill()
        else:
            frame_nr, frame = self.animation.get_keyframe(self.life, loop=False)
            self.texture = frame.texture
            self.radius = Explosion.frame_radius[frame_nr]  * self.scale[0]

    def owner(self):
        return self._owner

    def collision(self, sprites, delta):
        col =  first_collision(self, sprites, delta)
        return col 
    
    def mass(self):
        return 0 

    def heat(self):
        return None, self._heat

    def elasticity(self):
        return 0 

    def brittleness(self):
        return 0

    def hurt(self, *damage):
        return False

    def destroy(self, who, space):
        self.kill()
   

Explosion.load_resources(Path("assets/particles"))
