from ammunition import Ammunition
from weapon import Weapon
from projectile import Projectile
from model import *
from arcade import Sprite
from pyglet.math import Vec2, Vec3, Mat3
from star_math import from_homogeneous
from space import space

import math

class Ship(Sprite):
    @classmethod 
    def load_resources(cls, ship_path, projectile_path):
        Model.load_resources(ship_path)
        Ammunition.load_resources(projectile_path)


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


    def __rotmatrix(self):
        theta = (90-self.angle)
        return Mat3().rotate(theta)

    def collision(self, sprites):
        return None
    
    def accelerate(self, g):
        g = Vec3(g.x, g.y, 1.0)
        self.velocity += from_homogeneous(self.__rotmatrix() @ g)

    def hurt(self, kinetic, heat):
        self.hitpoints -= kinetic + heat # TODO resistance 
        if self.hitpoints <= 0: 
            self.kill()
    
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
                        pos += from_homogeneous(self.__rotmatrix() @ Vec3(offset.x, offset.y, 1))
                    space.add(Projectile(ammo, pos, self.angle, self.velocity))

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
