from arcade import Sprite, load_spritesheet, TextureAnimation, TextureKeyframe, load_sound
from pyglet.math import Vec2
from star_math import first_collision, sigmoid, repulsion
from fader import Fader
import random
import math

class Explosion(Sprite):
    textures=dict()
    sound = None 

    @classmethod
    def load_resources(cls):
        colors = ["White", "Cyan"]
        for color in colors: 
            sheet = load_spritesheet(f":textures:particles/StarOut{color}.png")
            cls.textures[color.lower()] = sheet.get_texture_grid((192,192), columns=5, count=40)
        cls.sound = load_sound(':sounds:explosion.wav')                                        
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
        self.textures = Explosion.textures[color]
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
        self.player = Fader(Explosion.sound, 
                            volume=sigmoid(radius, 50.0), 
                            pitch = 2.0/duration,
                            position = self)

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

    def distance(self, position):
        return Vec2(*self.position).distance(position) - self.radius

    def field_vector(self, ship):
        return repulsion(self.position, self.velocity, self.radius, ship.position, ship.velocity, ship.radius)

    def collision(self, sprites, delta):
        if self.sprite_lists:
            return first_collision(self, sprites, delta)
        else:
            return None, math.inf

    def move(self, delta):
        self.position += self.velocity * delta 
    
    def collide(self, against, space, hit_location, normal, delta):
        pass 
    
    def mass(self):
        return 0 

    def heat(self, distance, delta):
        if self.radius==0:
            falloff = 1.0
        else:
            falloff = 0.5 + distance / self.radius
        return self._heat * falloff * delta
    
    def elasticity(self):
        return 0 

    def brittleness(self):
        return 0

    def hurt(self, who, *damage):
        return False

    def destroy(self, who, space):
        self.kill()
   

