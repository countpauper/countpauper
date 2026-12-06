from weapon import *
from model import *
from arcade import Sprite
from pyglet.math import Vec3, Mat3

import math

class Ship:
    FUNCTION_FIRE1 = 1
    FUNCTION_FIRE2 = 2
    FUNCTION_FIRE3 = 3
    FUNCTION_THRUST_FWD = 4
    FUNCTION_THRUST_READ =5
    FUNCTION_THRUST_LEFT = 6 
    FUNCTION_TRHUST_RIGHT = 7

    def __init__(self, model):
        self.model = model
        self.weapons = {
            Ship.FUNCTION_FIRE1:Weapon(), 
            Ship.FUNCTION_FIRE2:None, 
            Ship.FUNCTION_FIRE3:None}
        self.sprite = Sprite(self.model.texture)
        self.sprite.center_x = 0
        self.sprite.center_y = 0
        self.sprite.scale = model.length / self.sprite.texture.height
        self.velocity  = Vec3(0,0, 1.0)

    def rotate(self, degrees):
        self.sprite.turn_right(degrees)

    def accelerate(self, g):
        theta = (90-self.sprite.angle)
        rot = Mat3().rotate(theta)
        dv = rot @ g
        self.velocity += dv
        print(f"Accelerate {g.length()}, velocity {self.velocity.length()}")

    def update(self, delta):
        self.velocity *= (1.0-self.model.friction * delta)
        self.sprite.center_x += self.velocity.x * delta
        self.sprite.center_y += self.velocity.y * delta

        for weapon in self.weapons.values():
            if weapon: 
                if ammo:= weapon.fire(delta):
                    print(f"Fire {ammo.name}")

    def trigger(self, function):
        if weapon := self.weapons.get(function):
            weapon.trigger()

    def release(self, function):
        if weapon := self.weapons.get(function):
            weapon.release()