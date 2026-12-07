from arcade import load_texture, resources as arcade_resources

class Ammunition: 
    @classmethod 
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("projectiles", path.resolve())
        cls.texture = {
            "sabot":load_texture(":projectiles:sabot.png")
        }
    def __init__(self):
        self.name = "sabot"
        self.texture = Ammunition.texture.get(self.name)
        self.speed = 150    # m/sec
        self.life = 5       # sec
        self.kinetic = 2    # hp/hit at 0 distance
        self.heat = 0       # hp/hit at 0 distance
        self.radius = 0     # m
