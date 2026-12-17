from arcade import load_texture, resources as arcade_resources
from pathlib import Path

class Ammunition: 
    texture = dict()

    @classmethod 
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("projectiles", path.resolve())
        # TODO add other projectile textures
        cls.textures = dict(
            dart=load_texture(":projectiles:dart.png"),
            bullet=load_texture(":projectiles:dart.png"),
            beam=load_texture(":projectiles:dart.png"),
            rocket=load_texture(":projectiles:dart.png"),
            mine=load_texture(":projectiles:dart.png"),
            missile=load_texture(":projectiles:dart.png"),
            torpedo=load_texture(":projectiles:dart.png")
        )
    
    def __init__(self, **kwargs):
        self.name = kwargs.get("name")
        if self.name:
            self.texture = Ammunition.textures[self.name]
        else:
            self.texture = Ammunition.textures["dart"]
        self.speed = kwargs.get("speed", 1000)   # m/sec
        self.life = kwargs.get("life", 1)        # sec
        self.heat = kwargs.get("heat", 0)        # hp/hit at 0 distance
        self.radius = 0     # impact radius (m)
        self.mass = kwargs.get("mass", 100)  # kg 
        self.elasticity = 0.1
        self.brittleness = 0.2
     
Ammunition.load_resources(Path("assets/projectiles"))