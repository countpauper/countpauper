from weapon import Weapon
from arcade import load_texture, resources as arcade_resources
import math
from pyglet.math import Vec2
from pathlib import Path


class Thruster:
    FUNCTION_FWD = 4
    FUNCTION_BACK =5
    FUNCTION_LEFT = 6 
    FUNCTION_RIGHT = 7
    
    def __init__(self, acceleration, agility=0.5):
        self.acceleration = acceleration
        self.agility = agility
        self.mass = acceleration.length() * 100

class Model:
    FUNCTION_DESTRUCT = 8
    FUNCTION_CHEAT = 9

    @classmethod 
    def load_resources(cls, path):
        arcade_resources.add_resource_handle("ships", path.resolve())
        cls.texture = load_texture(":ships:basic.png")

    def __init__(self):
        self.name = "basic"
        self.texture = Model.texture 
        self.rotation_agility = 0.5                 # power curve exponent. TODO from mass/engine size
        self.rotation_speed = 360.0

        self.weapon = Weapon("railgun", slot=0, ammo="dart", rate=2.0, speed=1000, mass=150, heat=100)

        self.thrusters={
            Thruster.FUNCTION_FWD:Thruster(Vec2(100, 0), 0.5),
            Thruster.FUNCTION_BACK:Thruster(Vec2(-200, 0), 0.5),
            Thruster.FUNCTION_RIGHT:Thruster(Vec2(0, -50), 0.45),
            Thruster.FUNCTION_LEFT:Thruster(Vec2(0, 50), 0.45)
        } 
        self.mount=[Vec2(18,0), None, Vec2(12,12), None]

        self.friction = 0.1                 # temporary until auto pilot brakes to hover 
        self.length = 32    # meter 
        self.armor = 10000 
        self.elasticity = 0.5 
        self.brittleness = 2                # roughly linear with Charpy impact energy (J)

    def mass(self): 
        # 1m thick hardned steel sphere + engines 
        # TODO armor amount as weight? 
        return math.pi * self.length * self.length * 7900 + sum(t.mass for t in self.thrusters.values())    
 
    def rotation(self, rate):
        REFERENCE_RATE = 2000   # approximate maximum mouse per impulse move in pixels/sec 
        rotation_scalar = self.rotation_speed /  math.pow(REFERENCE_RATE, self.rotation_agility)
        if rate > 0:
            return rotation_scalar * math.pow(rate, self.rotation_agility)
        else:
            return -rotation_scalar * math.pow(-rate, self.rotation_agility)

    def thrust(self, rate):
        REFERENCE_RATE = 2000   # approximate maximum mouse per impulse move in pixels/sec 
        if rate > 0:
            thruster = self.thrusters[Thruster.FUNCTION_FWD]
        else:
            thruster = self.thrusters[Thruster.FUNCTION_BACK]
            rate = - rate 
        acceleration_scalar = math.pow(rate, thruster.agility) /  math.pow(REFERENCE_RATE, thruster.agility)
        return thruster.acceleration * acceleration_scalar


Model.load_resources(Path("assets/ships"))
