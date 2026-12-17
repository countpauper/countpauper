from weapon import Weapon
from model import Thruster, Model
import arcade 
from pyglet.math import Vec3

class Dummy:
    def __init__(self):
        self.ship = None
        
    def horizontal(self, delta):
        pass

    def vertical(self, delta):
        pass

    def button_down(self, button, modifiers):
        pass

    def button_up(self, button, modifiers):
        pass

    def update(self, delta):
        pass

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
                   ord('d'):Thruster.FUNCTION_RIGHT,
                   ord('c'):Model.FUNCTION_CHEAT,
                   65288:Model.FUNCTION_DESTRUCT}


    def horizontal(self, delta):
        self.dh += delta 

    def vertical(self, delta):
         self.dv += delta

    def button_down(self, button, modifiers):
        if fn := self.map.get(button):
            self.ship.trigger(fn)
        else:
            super(Control, self).button_down(button, modifiers)

    def button_up(self, button, modifiers):
        if fn := self.map.get(button):
             self.ship.release(fn)
        else:
            super(Control, self).button_up(button, modifiers)

    def update(self, delta):
        if self.dh:
            rotation = self.ship.model.rotation(self.dh / delta)
            rotation *= delta
            self.ship.rotate(rotation)
            self.dh = 0

        # disabled mouse throttle to avoid janky movement
        # if self.dv:
        #     acceleration = self.ship.model.thrust(self.dv / delta)
        #     acceleration *= delta 
        #     self.ship.accelerate(acceleration)
        #     self.dv = 0