from arcade import load_texture, resources as arcade_resources
from pathlib import Path

class Ammunition: 
    texture = dict()

    @classmethod 
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("projectiles", path.resolve())
        cls.texture = {
            "sabot":load_texture(":projectiles:sabot.png")
        }
    
    def __init__(self, **kwargs):
        self.name = kwargs.get("name")
        if self.name:
            self.texture = Ammunition.texture.get(self.name)
        else:
            self.texture = Ammunition.texture.get("sabot")
        self.speed = kwargs.get("speed", 1000)    # m/sec
        self.life = kwargs.get("life", 1)        # sec
        self.kinetic = 2    # hp/hit at 0 distance
        self.heat = 0       # hp/hit at 0 distance
        self.radius = 0     # impact radius (m)

Ammunition.load_resources(Path("assets/projectiles"))