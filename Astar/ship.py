from projectile import Projectile
from model import *
from arcade import Sprite
from star_math import rotate, first_collision
from space import space
from explosion import Explosion
from pyglet.math import Vec2

import math

class Ship(Sprite):

    def __init__(self, model):
        self.model = model
        super(Ship,self).__init__(self.model.texture, 
                                  center_x = 0, center_y = 0, angle=0)
        self.velocity = Vec2(0,0)
        self.scale = model.length / self.texture.height
        self.radius = model.length * 0.5 
        self.hitpoints = model.armor
        self.weapon_functions = { 
            Weapon.FUNCTION_FIRE1: [0,1],
            Weapon.FUNCTION_FIRE2: [2],
            Weapon.FUNCTION_FIRE3: [3]
        }
        self.weapons = [
            model.weapon,
            None, 
            None,
            None]

        self.thrusters = {
            thruster: False for thruster in self.model.thrusters
        }
        self.credits = 0

        # TODO split 
        self.engine_player=None
        self.engine_fade_speed = 0

    def owner(self):
        return self
    
    def rotate(self, degrees):
        self.turn_right(degrees)

    def mass(self):
        return self.model.mass() # ammo is negligeble 

    def heat(self):
        return None, 0
    
    def elasticity(self):
        return self.model.elasticity 

    def brittleness(self):
        return self.model.brittleness 
    
    def collision(self, sprites, delta):
        return first_collision(self, sprites, delta)
    
    def accelerate(self, g):
        self.velocity += rotate(g, 90 - self.angle)

    def hurt(self, *damage):
        self.hitpoints -= sum(damage)
        if self.hitpoints <= 0: 
            return True
        return False

    def destroy(self, who, space):
        self.kill()
        self.hitpoints = 0
        space.add(Explosion(self.position, radius=100, owner=self.owner(), duration=1.5))

    def update(self, delta):
        for thruster, triggered in self.thrusters.items(): 
            if triggered: 
                self.accelerate(self.model.thrusters[thruster].acceleration * delta)

        self.velocity *= (1.0-self.model.friction * delta)

        for weapon in self.weapons:
            if weapon: 
                if ammo:= weapon.fire(delta):
                    pos = self.position
                    if offset:= self.model.mount[weapon.slot]:
                        pos += rotate(offset, 90 - self.angle)
                        space.add(Projectile(ammo, pos, self.angle, self.velocity, self.owner()))
        if self.engine_player and self.engine_fade_speed:
            volume = self.engine_player.volume + self.engine_fade_speed * delta 
            if volume<=0:
                self.engine_player.delete()
                self.engine_player = None 
            else:
                if volume>=1.0:
                    self.engine_fade_speed = 0.0
                    volume = 1.0
                self.engine_player.volume = volume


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
                self.engine_fade_speed = 0
                self.engine_player = self.model.thrusters[function].sound.play(loop=True, volume=1.0)
        elif function == Model.FUNCTION_DESTRUCT:
            self.destroy(self.owner(), space)
        elif function == Model.FUNCTION_CHEAT:
            self.credits += 10000
    
    def release(self, function):
        for weapon in self.get_weapons_by_function(function):
            weapon.release()
        if function in self.thrusters:
            self.thrusters[function] = False
            if all(not on for on in self.thrusters.values()):
               self.engine_fade_speed = -2.0
             

    def pay(self, earned):
        self.credits += earned 
        return earned 
    
    def repair(self, hitpoints):
        repair = min(self.model.armor - self.hitpoints, hitpoints)
        self.hitpoints += repair
        return repair 
    
