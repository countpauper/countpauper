from weapon import Weapon
from model import Thruster, Model
from arcade import MOUSE_BUTTON_LEFT, MOUSE_BUTTON_RIGHT, MOUSE_BUTTON_MIDDLE
from pyglet import clock

class Dummy:
    def __init__(self):
        self._ship = None
        self.name = "dummy"

    def horizontal(self, delta):
        pass

    def vertical(self, delta):
        pass

    def scroll_horizontal(self, delta):
        pass

    def scroll_vertical(self, delta):
        pass

    def button_down(self, button, modifiers):
        pass

    def button_up(self, button, modifiers):
        pass

    def update(self, delta):
        pass

    def is_player(self):
        return False

    def ship(self):
        return self._ship 

    def pay(self, earned):
        pass

    def respawn(self, dt:float, old_ship):
        pass

    def attacked(self, by):
        pass

    def eject(self, ship):
        pass

class Control(Dummy):
    FUNCTION_HORIZONTAL = 1
    FUNCTION_VERTICAL = 2
    FUNCTION_SCROLL_HORIZONTAL = 3
    FUNCTION_SCROLL_VERTICAL = 4
    FUNCTION_ZOOM_IN = 5
    FUNCTION_ZOOM_OUT = 6
    FUNZCTION_ZOOM_RESET = 7 

    FUNCTION_MENU = 100
    FUNCTION_SHOP = 101

    insurance_fraction=0.25

    def __init__(self):
        self.listeners =[]
        self.dh = 0 
        self.dv = 0
        self.credits = 0
        self._ship = None
        self.name = "player"
        self.map={ MOUSE_BUTTON_LEFT:Weapon.FUNCTION_FIRE1, 
                   MOUSE_BUTTON_RIGHT:Weapon.FUNCTION_FIRE2,
                   MOUSE_BUTTON_MIDDLE:Weapon.FUNCTION_FIRE3,
                   ord('w'):Thruster.FUNCTION_FWD,
                   ord('s'):Thruster.FUNCTION_BACK,
                   ord('a'):Thruster.FUNCTION_LEFT,
                   ord('d'):Thruster.FUNCTION_RIGHT,
                   ord('c'):Model.FUNCTION_CHEAT,
                   ord(' '):Control.FUNCTION_SHOP,
                   65307:Control.FUNCTION_MENU,
                   65288:Model.FUNCTION_DESTRUCT}

    def subscribe(self, listener):
        self.listeners.append(listener)
        if not self._ship:
            assert(hasattr(listener, 'pilot') and listener.pilot==self)
            self._ship = listener 
        
    def unsubscribe(self, listener):
        try:
            self.listeners.remove(listener)
            if self._ship == listener:
                self._ship = None
        except ValueError:
            pass
    
    def is_player(self):
        return True

    def horizontal(self, delta):
        self.dh += delta 

    def vertical(self, delta):
         self.dv += delta

    def scroll_horizontal(self, delta):
        for l in self.listeners: 
            if l.joy(Control.FUNCTION_SCROLL_HORIZONTAL, delta, 0.0):
                break
        else:
            super(Control, self).scroll_horizontal(delta)

    def scroll_vertical(self, delta):
        for l in self.listeners: 
            if l.joy(Control.FUNCTION_SCROLL_VERTICAL, delta, 0.0):
                break
        else:
            super(Control, self).scroll_vertical(delta)


    def button_down(self, button, modifiers):
        if fn := self.map.get(button):
            for l in self.listeners: 
                if l.trigger(fn):       
                    break
        else:
            super(Control, self).button_down(button, modifiers)

    def button_up(self, button, modifiers):
        if fn := self.map.get(button):
             for l in self.listeners:
                 if l.release(fn):
                     break
        else:
            super(Control, self).button_up(button, modifiers)

    def update(self, delta):
        if self.dh:
            for l in self.listeners:
                if l.joy(Control.FUNCTION_HORIZONTAL,self.dh, delta):
                    break
        self.dh = 0
        if self.dv:
            for l in self.listeners: 
                if l.joy(Control.FUNCTION_VERTICAL, self.dv, delta):
                    break
        self.dv = 0

    def pay(self, earned):
        self.credits += earned 
        return earned 

    def kill(self, victim):
        pass

    def respawn(self, dt:float, old_ship):
        new_ship = old_ship.respawn()
        self.credits -= int(new_ship.sell_price() * Control.insurance_fraction)
        self.subscribe(new_ship)

    def eject(self, ship):
        clock.schedule_once(self.respawn, 2.5, ship)
        self.unsubscribe(ship)