from arcade import load_texture, resources as arcade_resources
from pathlib import Path

class Ammunition: 
    texture = dict()

    @classmethod 
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("projectiles", path.resolve())
        cls.texture = {
            "dart":load_texture(":projectiles:dart.png")
        }
    
    def __init__(self, **kwargs):
        self.name = kwargs.get("name")
        if self.name:
            self.texture = Ammunition.texture.get(self.name)
        else:
            self.texture = Ammunition.texture.get("dart")
        self.speed = kwargs.get("speed", 1000)    # m/sec
        self.life = kwargs.get("life", 1)        # sec
        self.heat = 0       # hp/hit at 0 distance
        self.radius = 0     # impact radius (m)
        self.mass = 150     # kg 10cm diameter x 1m tungsten/uranium dart 
        self.elasticity = 0.1
        self.brittleness = 0.1
     
Ammunition.load_resources(Path("assets/projectiles"))