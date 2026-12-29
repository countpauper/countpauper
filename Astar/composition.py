from arcade import load_spritesheet
from arcade.types import Color
from parameter import *
from loot import *
import random

class Composition:
    textures = None

    @classmethod
    def load_resources(cls):
       sheet = load_spritesheet(":textures:asteroids.png")
       cls.textures = sheet.get_texture_grid((128,128), columns=16, count=80)
    
    def __init__(self, shapes:RandomInt, color:RandomAny, minimum_size, size:RandomFloat, loot, density, hitpoints, elasticity, brittleness):
        self.shapes = shapes        # random texture index
        self._color = color          # random tuple with RGB
        self.minimum_size = minimum_size  # minimum of random sizes and when shrinking debris
        self.size = size            # Random parameter in meter 
        self.loot = loot            # loot awarded when destroyed 
        self.density = density      # kg/m3 
        self.hitpoints = hitpoints  # hitpoints per m of radius 
        self.elasticity = elasticity # fraction of kinetic energy maintained during collision [0..1]
        self.brittleness = brittleness # some relative factor determining damage during collision 
        self.debris = None           # ParamPopulation of composition/object, size spawned on destruction
    
    def texture(self):
        return Composition.textures[self.shapes()]
    
    def radius(self):
        return max(self.minimum_size, self.size())

    def color(self):
        c = self._color()
        return Color(int(c[0]), int(c[1]), int(c[2]))
    
    def random_debris(self):
        if self.debris:                 
            option, size = self.debris()
            return option, size()
        else:
            return None, 0

rock = Composition(
    shapes = ParamChoice(range(0, 16)),
    color=ParamLerp((160,255,225),(255,255,255)),
    minimum_size = 7.0, 
    size = ParamGauss(64.0, 32.0),
    loot = None,
    density = 3000,
    hitpoints = 5000,
    elasticity=0.3,
    brittleness=9)

mineral = Composition(
    shapes = ParamChoice(range(16,32)),
    color= Param((255,255,255)),
    minimum_size = 10.0, 
    size = ParamGauss(32.0, 16.0),
    loot = Gems(0.000001),
    density = 2800,
    hitpoints = 8000,
    elasticity=0.4,
    brittleness=6)

metal = Composition(
    shapes = ParamChoice(range(48,64)),
    color= ParamLerp((200,200,225),(255,255,255)),
    minimum_size = 5.0, 
    size = ParamGauss(32.0, 16.0),
    loot = None,
    density = 7000,
    hitpoints = 10000,
    elasticity=0.5,
    brittleness=4)

health = Composition(
    shapes = ParamChoice(range(64,67)),
    color= Param((255,255,255)),
    minimum_size = 12.0, 
    size = Param(32.0),
    loot = Repair(3000), 
    density = 1,
    hitpoints = 1000,
    elasticity = 0.5,
    brittleness=7
)

station = Composition(
    shapes = ParamChoice(range(76,80)),
    color= Param((255,255,255)),
    minimum_size = 128.0, 
    size = Param(128),
    loot = None, 
    density = 0.5,
    hitpoints = 25000,
    elasticity = 0.7,
    brittleness=8
)

treasure = Composition(
    shapes = ParamChoice(range(73,76)),
    color= Param((255,255,255)),
    minimum_size = 12.0, 
    size = Param(32.0),
    loot = Treasure(5000), 
    density = 1,
    hitpoints = 1000,
    elasticity = 0.5,
    brittleness=7
)

rock.debris=ParamPopulation(
    (0.5, (rock, ParamUniform(0.2,0.65))),
    (0.3, (mineral, ParamUniform(0.3, 0.5))),
    (0.2, (metal, ParamUniform(0.1, 0.4)))
    # TODO monster
)

mineral.debris=None
    # TODO gems 
    # TODO rock 
    # TODO dust 

metal.debris=ParamPopulation(
    (0.4, (rock, ParamUniform(0.3, 0.5))),
    (0.375, (metal, ParamUniform(0.2, 0.4))),
    (0.1, (health, Param(0.8))),
    (0.025, (treasure, Param(0.8)))
)

station.debris=ParamPopulation(
    (0.4, (metal, ParamUniform(0.1, 0.2))),
    (0.3, (health, Param(0.25))),
    (0.3, (treasure, Param(0.25)))
)

