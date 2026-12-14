from weapon import Weapon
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
        self.weapons = {
            Weapon.FUNCTION_FIRE1:Weapon("railgun", 2.0, Vec2(18,0)), 
            Weapon.FUNCTION_FIRE2:None, 
            Weapon.FUNCTION_FIRE3:None}
        self.thrusters = {
            thruster: False for thruster in self.model.thrusters
        }
        self.credits = 0

    def owner(self):
        return self
    
    def rotate(self, degrees):
        self.turn_right(degrees)

    def mass(self):
        return self.model.mass() # ammo is negligeble 

    def elasticity(self):
        return self.model.elasticity 

    def brittleness(self):
        return self.model.brittleness 
    
    def collision(self, sprites, dt):
        return first_collision(self, sprites, dt)
    
    def accelerate(self, g):
        self.velocity += rotate(g, 90 - self.angle)

    def hurt(self, *damage):
        self.hitpoints -= sum(damage)
        if self.hitpoints <= 0: 
            print(f"{self.model.name} ship died {self.hitpoints}")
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

        for weapon in self.weapons.values():
            if weapon: 
                if ammo:= weapon.fire(delta):
                    pos = self.position
                    if offset:= weapon.offset:
                        pos += rotate(offset, 90 - self.angle)
                    space.add(Projectile(ammo, pos, self.angle, self.velocity, self.owner()))

    def trigger(self, function):
        if weapon := self.weapons.get(function):
            weapon.trigger()
        if function in self.thrusters:
            self.thrusters[function] = True
        if function == Model.FUNCTION_DESTRUCT:
            self.destroy(self.owner(), space)
    
    def release(self, function):
        if weapon := self.weapons.get(function):
            weapon.release()
        if function in self.thrusters:
            self.thrusters[function] = False

    def pay(self, earned):
        self.credits += earned 
        return earned 
    
    def repair(self, hitpoints):
        repair = min(self.model.armor - self.hitpoints, hitpoints)
        self.hitpoints += repair
        return repair 
    
