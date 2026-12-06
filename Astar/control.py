import math

class Dummy:
    def horizontal(self, delta):
        print(f"horizontal {delta} ")

    def vertical(self, delta):
        print(f"vertical {delta} ")

    def button_down(self, button):
        print(f"Button down {button} ")

    def button_up(self, button):
        print(f"Button up {button} ")

    def update(self, delta):
        print(f"Tick {delta*1000} ms")

class Control(Dummy):
    def __init__(self, ship):
        self.ship = ship
        self.dh = 0 
        self.dv = 0

    def horizontal(self, delta):
        self.dh += self.ship.model.rotate(delta)

    def update(self, delta):
        if self.dh:
            rotation = self.ship.model.rotate(self.dh / delta)
            print(f"dh {self.dh:.3f} over {delta*1000:.1f}ms => speed {rotation:.1f} deg/s = {rotation * delta:.3f} deg")
            rotation *= delta
            self.ship.sprite.turn_right(rotation)
            self.dh = 0

    
    