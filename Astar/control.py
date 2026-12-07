from weapon import Weapon
from model import Thruster
import arcade 
from pyglet.math import Vec3

class Dummy:
    def __init__(self):
        self.ship = None
        
    def horizontal(self, delta):
        print(f"horizontal {delta} ")

    def vertical(self, delta):
        print(f"vertical {delta} ")

    def button_down(self, button, modifiers):
        print(f"Button down {button} ")

    def button_up(self, button, modifiers):
        print(f"Button up {button} ")

    def update(self, delta):
        print(f"Tick {delta*1000} ms")

class Control(Dummy):

    def __init__(self, ship):
        self.ship = ship
        self.dh = 0 
        self.dv = 0
        self.map={arcade.MOUSE_BUTTON_LEFT:Weapon.FUNCTION_FIRE1, 
                   arcade.MOUSE_BUTTON_RIGHT:Weapon.FUNCTION_FIRE2,
                   arcade.MOUSE_BUTTON_MIDDLE:Weapon.FUNCTION_FIRE3,
                   ord('w'):Thruster.FUNCTION_FWD,
                   ord('s'):Thruster.FUNCTION_BACK,
                   ord('a'):Thruster.FUNCTION_LEFT,
                   ord('d'):Thruster.FUNCTION_RIGHT}
        

    def horizontal(self, delta):
        self.dh += delta 

    # def vertical(self, delta):
    #     self.dv += delta

    def button_down(self, button, modifiers):
        for key, fn in self.map.items():
            if key == button:
                self.ship.trigger(fn)
                break
        else:
            super(Control, self).button_down(button, modifiers)

    def button_up(self, button, modifiers):
        for key, fn in self.map.items():
            if key == button:
                self.ship.release(fn)
                break
        else:
            super(Control, self).button_down(button, modifiers)

    def update(self, delta):
        if self.dh:
            rotation = self.ship.model.rotation(self.dh / delta)
           #  print(f"Horizontal {self.dh} / {delta*1000}ms = {self.dh/delta} rate. Rotation {rotation} deg/sec")
            rotation *= delta
            self.ship.rotate(rotation)
            self.dh = 0

        if self.dv:
            acceleration = self.ship.model.thrust(self.dv / delta)
            acceleration *= delta 
            self.ship.accelerate(acceleration)
            self.dv = 0