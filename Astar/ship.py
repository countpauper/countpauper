from projectile import Projectile
from model import *
from body import Body
from star_math import rotate
from control import Control
from weapon import Weapon
from space import space
from explosion import Explosion
from fader import Fader
from pyglet.math import Vec2
from arcade import load_sound 
import math

class Ship(Body):
        
    def __init__(self, model):
        self.model = model
        super(Ship,self).__init__(texture=self.model.texture, 
                                  position=Vec2(0,0), angle=0)
        self.set_model(model)
        
        self.weapon_functions = { 
            Weapon.FUNCTION_FIRE1: [0,1],
            Weapon.FUNCTION_FIRE2: [2],
            Weapon.FUNCTION_FIRE3: [3]
        }

        self.credits = 0
        self.engine_player=Fader()
        self.collision_sound = load_sound(":sounds:bump.wav")

    def set_model(self, model):
        self.model = model
        self.texture = self.model.texture
        self.scale = self.model.length / self.texture.height
        self.radius = self.model.length * 0.5 
        self.hitpoints = self.model.armor

        self.weapons = [None] * 5
        model.weapon.award(self, 1)
        self.thrusters = {
            thruster: False for thruster in self.model.thrusters
        }
    def owner(self):
        return self

    def joy(self, fn, force, delta):
        if fn==Control.FUNCTION_HORIZONTAL:
            degrees = self.model.rotation(force / delta)
            degrees *= delta
            self.turn_right(degrees)
            return True
        else:
            return False
        
    def mass(self):
        return self.model.mass()    # carried ammo mass is negligeble 

    def elasticity(self):
        return self.model.elasticity 

    def brittleness(self):
        return self.model.brittleness 
    
    def hurt(self, *damage):
        self.hitpoints -= sum(damage)
        if self.hitpoints <= 0: 
            return True
        return False

    def destroy(self, who, space):
        if self.sprite_lists:
            self.kill()
            space.add(Explosion(self.position, radius=100, owner=self.owner(), duration=1.5))
        self.hitpoints = 0

    def update(self, delta):
        for thruster, triggered in self.thrusters.items(): 
            if triggered: 
                self.accelerate(self.model.thrusters[thruster].acceleration * delta)
        self.velocity *= (1.0-self.model.friction * delta)

        for weapon in self.weapons:
            if weapon: 
                if projectile:= weapon.fire(delta, self):
                    space.add(projectile)
        if self.engine_player:
            # clicking self.engine_player.pitch(self.velocity_pitch())
            if not self.engine_player.update(delta):
                self.engine_player = None


    def get_weapons_by_function(self, function):
        if weapon_slots := self.weapon_functions.get(function):
            return [self.weapons[slot] for slot in weapon_slots if self.weapons[slot]]
        else:
            return []

    def trigger(self, function):
        if weapons := self.get_weapons_by_function(function):
            for weapon in weapons:
                weapon.trigger()
            return True 

        elif function in self.thrusters:
            self.thrusters[function] = True
            if self.engine_player is None:
                self.engine_player = Fader(self.model.thrusters[function].sound, 
                                           loop=True,
                                           position=self)
            else:
                self.engine_player.fade(1.0)
            return True        
        elif function == Model.FUNCTION_DESTRUCT:
            self.destroy(self.owner(), space)
            return True
        elif function == Model.FUNCTION_CHEAT:
            self.credits += 10000
            return True
        return False
        
    def velocity_pitch(self):
        return  math.pow(self.velocity.length(), 0.2)
    
    def release(self, function):
        if weapons := self.get_weapons_by_function(function):
            for weapon in weapons:
                weapon.release()
            return True
        elif function in self.thrusters:
            self.thrusters[function] = False
            if all(not on for on in self.thrusters.values()):
               self.engine_player.fade_out(-2.0)
            return True 
        else:
            return False    

    def pay(self, earned):
        self.credits += earned 
        return earned 

    def sell_price(self):
        return self.model.price() * 0.5   
    
    def has(self, item):
        if isinstance(item, Model):
            if item==self.model:
                return [self] 
        elif isinstance(item, Design):
            if slots:=self.model.compatible_slots(item):
                return [weapon for slot in slots if (weapon:=self.weapons[slot]) and weapon.design==item]
        else:
            return [item] if item.full(self) else []

    def compatible(self, item):
        if isinstance(item, Model):
            return True 
        elif isinstance(item, Design):
            if slots:=self.model.compatible_slots(item):
                return any(self.weapons[slot] is None for slot in slots)
            else:
                return False
        else:
            return True # Loot

    def health_fraction(self):
        return float(self.hitpoints) / float(self.model.armor)
            
    def repair(self, hitpoints):
        repair = min(self.model.armor - self.hitpoints, hitpoints)
        self.hitpoints += repair
        return repair 
    