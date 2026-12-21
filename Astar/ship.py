from projectile import Projectile
from model import *
from body import Body
from star_math import rotate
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
        self.scale = model.length / self.texture.height
        self.radius = model.length * 0.5 
        self.hitpoints = model.armor
        self.weapon_functions = { 
            Weapon.FUNCTION_FIRE1: [0,1],
            Weapon.FUNCTION_FIRE2: [2],
            Weapon.FUNCTION_FIRE3: [3]
        }
        self.weapons = [
            Weapon(model.weapon),
            None, 
            None,
            None]

        self.thrusters = {
            thruster: False for thruster in self.model.thrusters
        }
        self.credits = 0
        self.engine_player=Fader()
        self.collision_sound = load_sound(":sounds:bump.wav")

    def owner(self):
        return self
    
    def rotate(self, degrees):
        self.turn_right(degrees)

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
                if ammo:= weapon.fire(delta, self):
                    # TODO this can all be done by fire except adding it to space ?
                    pos = self.position
                    if offset:= self.model.mount[weapon.design.slot]:
                        pos += rotate(offset, 90 - self.angle)
                        space.add(Projectile(ammo, pos, self.angle, self.velocity, self.owner()))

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
        for weapon in self.get_weapons_by_function(function):
            weapon.trigger()
        if function in self.thrusters:
            self.thrusters[function] = True
            if self.engine_player is None:
                self.engine_player = Fader(self.model.thrusters[function].sound, 
                                           loop=True,
                                           position=self)
            else:
                self.engine_player.fade(1.0)

        elif function == Model.FUNCTION_DESTRUCT:
            self.destroy(self.owner(), space)
        elif function == Model.FUNCTION_CHEAT:
            self.credits += 10000

    def velocity_pitch(self):
        return  math.pow(self.velocity.length(), 0.2)
    
    def release(self, function):
        for weapon in self.get_weapons_by_function(function):
            weapon.release()
        if function in self.thrusters:
            self.thrusters[function] = False
            if all(not on for on in self.thrusters.values()):
               self.engine_player.fade_out(-2.0)
             

    def pay(self, earned):
        self.credits += earned 
        return earned 
    
    def repair(self, hitpoints):
        repair = min(self.model.armor - self.hitpoints, hitpoints)
        self.hitpoints += repair
        return repair 
    