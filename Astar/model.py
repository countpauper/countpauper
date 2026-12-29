from arcade import load_spritesheet, load_sound, Texture
import math
from pyglet.math import Vec2, clamp

class Thruster:
    FUNCTION_FWD = 10
    FUNCTION_BACK =11
    FUNCTION_LEFT = 12 
    FUNCTION_RIGHT = 13

    sound = None    

    @classmethod 
    def load_resources(cls):
        cls.sound = load_sound(':sounds:engine.wav')

    def __init__(self, acceleration, agility=0.5):
        self.acceleration = acceleration
        self.mass = acceleration.length() * 100
        self.sound = Thruster.sound 
    
class Model:
    FUNCTION_DESTRUCT = 14
    FUNCTION_CHEAT = 15

    player_textures = dict()
    hostile_textures=dict()
    collision_sound = None
    max_radius = 30

    default = None

    @classmethod 
    def load_resources(cls):
        sheet = load_spritesheet(f":textures:ships.png")
        texture_sheet = sheet.get_texture_grid((64,64), columns=8, count=16)
        cls.player_textures = dict(
            basic=texture_sheet[0],
            bomber=texture_sheet[1],
            corvette=texture_sheet[2],
            fighter=texture_sheet[3],
            frigate=texture_sheet[4],
            interceptor=texture_sheet[5],
            miner=texture_sheet[6],
            scout=texture_sheet[7],
        )
        cls.hostile_textures = dict(
            basic=texture_sheet[8],
            bomber=texture_sheet[9],
            corvette=texture_sheet[10],
            fighter=texture_sheet[11],
            frigate=texture_sheet[12],
            interceptor=texture_sheet[13],
            miner=texture_sheet[14],
            scout=texture_sheet[15],
        )
        Thruster.load_resources()
        cls.collision_sound = load_sound(":sounds:bump.wav")

    def __init__(self, name: str, **kwargs):
        self.name=name
        self.agility = kwargs.get("agility", 0.5)  #  power curve exponent. TODO from mass/engine size
        self.rotation_speed = kwargs.get("rotation", 360.0) # degrees per second 

        self.weapon = kwargs.get("weapon", None)
        acceleration = kwargs.get("acceleration", 50)
        maneuverability = kwargs.get("maneuverability", 0.5)
        self.thrusters={
            Thruster.FUNCTION_FWD:Thruster(Vec2(acceleration, 0), 0.5),
            Thruster.FUNCTION_BACK:Thruster(Vec2(-1 * (1 + maneuverability) * acceleration, 0), 0.5),
            Thruster.FUNCTION_RIGHT:Thruster(Vec2(0, -1.0 * maneuverability * acceleration), 0.45),
            Thruster.FUNCTION_LEFT:Thruster(Vec2(0, 1.0 * maneuverability * acceleration), 0.45)
        } 
        # todo from kwargs.slot
        self.mount=[Vec2(*v) if v else None for v in kwargs.get("mounts", [None] * 5)]

        self.friction = 0.1                 # temporary until auto pilot brakes to hover
        self.radius = kwargs.get("radius", 0)    # meter
        Model.max_radius = max(Model.max_radius, self.radius)
        self.armor = kwargs.get("armor", 5000) 
        self.elasticity = 0.5 
        self.brittleness = 10 - kwargs.get('toughness', 2)   # roughly linear with Charpy impact energy (J)
        self._price = kwargs.get('price', 0)
        self.description = kwargs.get('description', "")

    def texture(self, player):
        if player:
            return Model.player_textures.get(self.name, Texture.create_empty("empty",(1,1)))
        else:
            return Model.hostile_textures.get(self.name, Texture.create_empty("empty",(1,1)))

    def price(self):
        return self._price 

    def award(self, player, amt):
        if amt>0:   
            player.set_model(self)
        return f"Boarded {self.name}"

    def compatible_slots(self, design):
        slots = [slot for slot in design.slots if self.mount[slot] is not None]
        if len(slots)==len(design.slots):
            return slots
        else:
            return []
        
    def mass(self): 
        # 1m thick hardned steel sphere + engines 
        # TODO armor amount as weight? 
        return math.pi * self.radius * self.radius * 7900 + sum(t.mass for t in self.thrusters.values())    
 
    def rotation(self, rate):
        REFERENCE_RATE = 2000   # approximate maximum mouse per impulse move in pixels/sec 
        rotation_scalar = self.rotation_speed /  math.pow(REFERENCE_RATE, self.agility)
        if rate > 0:
            return rotation_scalar * math.pow(rate, self.agility)
        else:
            return -rotation_scalar * math.pow(-rate, self.agility)

    def thrust(self, rate):
        REFERENCE_RATE = 2000   # approximate maximum mouse per impulse move in pixels/sec 
        if rate > 0:
            thruster = self.thrusters[Thruster.FUNCTION_FWD]
        else:
            thruster = self.thrusters[Thruster.FUNCTION_BACK]
            rate = - rate 
        acceleration_scalar = math.pow(rate, thruster.agility) /  math.pow(REFERENCE_RATE, thruster.agility)
        return thruster.acceleration * acceleration_scalar
    
    def clamp_acceleration(self, dv):
        return Vec2(
            clamp(dv.x, self.thrusters[Thruster.FUNCTION_BACK].acceleration.x, self.thrusters[Thruster.FUNCTION_FWD].acceleration.x),
            clamp(dv.y, self.thrusters[Thruster.FUNCTION_RIGHT].acceleration.y, self.thrusters[Thruster.FUNCTION_LEFT].acceleration.y),
        )
    
test = Model(name="", size=10, mounts=[(10,0),(-10,0), (0,0), (0,-10)])

