from arcade import load_spritesheet
from arcade.types import Color

import math

class Ammunition: 
    textures = dict()

    @classmethod 
    def load_resources(cls):
        sheet = load_spritesheet(":textures:projectiles.png")
        texture_sheet = sheet.get_texture_grid((16,16), columns=16, count=16)
        cls.textures = dict(
            dart=texture_sheet[0],
            bullet=texture_sheet[1],
            beam=texture_sheet[2],
            rocket=texture_sheet[3],
            missile=texture_sheet[4],
            torpedo=texture_sheet[5],
            mine=texture_sheet[6],
            drone=texture_sheet[7]
        )

    def __init__(self, **kwargs):
        self.name = kwargs.get("name")
        self.texture = Ammunition.textures[self.name] if self.name else None
        self.width = kwargs.get("width", 3.0)
        self.color = Color(*kwargs.get("color", (255, 255, 255, 255)))
        self.speed = kwargs.get("speed", math.inf)   # m/sec
        self.agility = kwargs.get('agility')
        self.life = kwargs.get("life", 1)        # sec
        self.falloff = kwargs.get('falloff')     # meter of half energy 
        self.heat = kwargs.get("heat", 0)        # hp/hit at 0 distance
        self.radius = kwargs.get("explosion", None) # impact radius (m)
        self.mass = kwargs.get("mass", 0 if self.speed==math.inf else 100)  # kg 
        self.elasticity = 0.1
        self.brittleness = 0.2

    def safe_range(self):
        min_range = 1
        range_margin = 0.9
        safe_radius = 1.75
        if self.speed == math.inf:
            if self.falloff:
                return range(min_range, int(self.falloff * 5.0 * range_margin))
            else:
                return range(min_range, 10000)
        else:
            return range(int(self.radius*safe_radius) if self.radius else min_range, int(self.life * self.speed * range_margin))