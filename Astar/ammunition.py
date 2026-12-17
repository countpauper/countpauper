from arcade import load_texture, resources as arcade_resources, load_spritesheet
from pathlib import Path
import math

class Ammunition: 
    texture = dict()

    @classmethod 
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("projectiles", path.resolve())
        sheet = load_spritesheet(":projectiles:projectiles.png")
        texture_sheet = sheet.get_texture_grid((16,16), columns=16, count=16)
        cls.textures = dict(
            dart=texture_sheet[0],
            bullet=texture_sheet[1],
            beam=texture_sheet[0],
            rocket=texture_sheet[0],
            mine=texture_sheet[0],
            missile=texture_sheet[0],
            torpedo=texture_sheet[0],
            drone=texture_sheet[0]
        )

    
    def __init__(self, **kwargs):
        self.name = kwargs.get("name")
        if self.name:
            self.texture = Ammunition.textures[self.name]
        else:
            self.texture = Ammunition.textures["dart"]
        self.speed = kwargs.get("speed", math.inf)   # m/sec
        self.agility = kwargs.get('agility')
        self.life = kwargs.get("life", 1)        # sec
        self.heat = kwargs.get("heat", 0)        # hp/hit at 0 distance
        self.radius = kwargs.get("explosion", None) # impact radius (m)
        self.mass = kwargs.get("mass", 100)  # kg 
        self.elasticity = 0.1
        self.brittleness = 0.2
     
Ammunition.load_resources(Path("assets/projectiles"))