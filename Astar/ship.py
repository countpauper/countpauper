from ammunition import Ammunition
from weapon import Weapon
from projectile import Projectile
from model import *
from arcade import Sprite
from star_math import rotate
from space import space
from pyglet.math import Vec2, Vec3, Mat3

import math

class Ship(Sprite):

    def __init__(self, model):
        self.model = model
        super(Ship,self).__init__(self.model.texture)
        self.center_x = 0
        self.center_y = 0
        self.velocity = Vec2(0,0)
        self.scale = model.length / self.texture.height
        self.radius = model.length * 0.5 
        self.hitpoints = model.armor
        self.weapons = {
            Weapon.FUNCTION_FIRE1:Weapon("railgun", 2.0, Vec2(18,0)), 
            Weapon.FUNCTION_FIRE2:None, 
            Weapon.FUNCTION_FIRE3:None}
        self.thrusters = {
            thruster: False for thruster in self.model.thrusters
        }

    def rotate(self, degrees):
        self.turn_right(degrees)

    def mass(self):
        return self.model.mass() # ammo is negligeble 

    def elasticity(self):
        return self.model.elasticity 

    def brittleness(self):
        return self.model.brittleness 
     
    
    def collision(self, sprites):
        return None
    
    def accelerate(self, g):
        self.velocity += rotate(g, 90 - self.angle)

    def damage(self, velocity):
        return []
    
    def hurt(self, *damage):
        self.hitpoints -= sum(damage)
        # if self.hitpoints <= 0: 
        #     self.kill()

    def explode(self, space):
        pass

    def update(self, delta):
        for thruster, triggered in self.thrusters.items(): 
            if triggered: 
                self.accelerate(self.model.thrusters[thruster].acceleration * delta)

        self.velocity *= (1.0-self.model.friction * delta)

        for weapon in self.weapons.values():
            if weapon: 
                if ammo:= weapon.fire(delta):
                    pos = self.position
                    if offset:= weapon.offset:
                        pos += rotate(offset, 90 - self.angle)
                    space.add(Projectile(ammo, pos, self.angle, self.velocity))
        print(f"Flying at {self.velocity.length()}m/s")
    def trigger(self, function):
        if weapon := self.weapons.get(function):
            weapon.trigger()
        if function in self.thrusters:
            self.thrusters[function] = True

    def release(self, function):
        if weapon := self.weapons.get(function):
            weapon.release()
        if function in self.thrusters:
            self.thrusters[function] = False

