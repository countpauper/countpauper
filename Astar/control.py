from ship import Ship
import arcade 
from pyglet.math import Vec3

class Dummy:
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
        self.fire={arcade.MOUSE_BUTTON_LEFT:Ship.FUNCTION_FIRE1, 
                   arcade.MOUSE_BUTTON_RIGHT:Ship.FUNCTION_FIRE2}

    def horizontal(self, delta):
        self.dh += delta 

    def vertical(self, delta):
        self.dv += delta

    def button_down(self, button, modifiers):
        for key, fn in self.fire.items():
            if key == button:
                self.ship.trigger(fn)

    def button_up(self, button, modifiers):
        for key, fn in self.fire.items():
            if key == button:
                self.ship.release(fn)
            
    def update(self, delta):
        if self.dh:
            rotation = self.ship.model.rotation(self.dh / delta)
           #  print(f"Horizontal {self.dh} / {delta*1000}ms = {self.dh/delta} rate. Rotation {rotation} deg/sec")
            rotation *= delta
            self.ship.rotate(rotation)
            self.dh = 0

        if self.dv:
            acceleration = self.ship.model.thrust(self.dv / delta)
            print(f"Vertical {self.dv} / {delta*1000}ms = {self.dv/delta} rate. Acceleration {acceleration} m/s^2")
            acceleration *= delta 
            self.ship.accelerate(Vec3(acceleration, 0, 1.0))
            self.dv = 0