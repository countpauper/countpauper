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

class Control(Dummy):
    def __init__(self, ship):
        self.ship = ship

    def horizontal(self, delta):
        # TODO multiply with agility 
        delta *= self.ship.model.rotation_agility
        self.ship.sprite.turn_right(delta)



    
    