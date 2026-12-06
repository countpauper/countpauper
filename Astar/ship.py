from weapon import *
from model import *
from arcade import Sprite, get_window
from pyglet.math import Vec2, Mat3
from star_math import from_homogeneous

import math

class Ship:
    def __init__(self, model):
        self.model = model
        self.weapons = {
            Weapon.FUNCTION_FIRE1:Weapon(), 
            Weapon.FUNCTION_FIRE2:None, 
            Weapon.FUNCTION_FIRE3:None}
        self.sprite = Sprite(self.model.texture)
        self.sprite.center_x = 0
        self.sprite.center_y = 0
        self.sprite.velocity = Vec2(0,0)
        self.sprite.scale = model.length / self.sprite.texture.height

    def rotate(self, degrees):
        self.sprite.turn_right(degrees)

    def accelerate(self, g):
        theta = (90-self.sprite.angle)
        rot = Mat3().rotate(theta)
        g = Vec3(g.x, g.y, 1.0)
        self.sprite.velocity += from_homogeneous(rot@g)

    def update(self, delta):
        self.sprite.velocity *= (1.0-self.model.friction * delta)

        for weapon in self.weapons.values():
            if weapon: 
                if ammo:= weapon.fire(delta):
                    get_window().add(Projectile(ammo, self.sprite.center_x, self.sprite.center_y, self.sprite.angle))

    def trigger(self, function):
        if weapon := self.weapons.get(function):
            weapon.trigger()
        if thruster := self.model.thrusters.get(function):
            thruster.trigger()

    def release(self, function):
        if weapon := self.weapons.get(function):
            weapon.release()
        if thruster := self.model.thrusters.get(function):
            thruster.trigger()
