from model import Model 
from ship import Ship
from loot import Treasure
import random

class Pirate:
    spawn_radius = (3000, 5000)     # Spawn min and max distance from camera 
    max_radius = Model.max_radius   # Largest pirate radius, used for spawn radius margin
    bounty_fraction = 0.1           # fraction of sell price of pirate ship awarded as bounty loot
    rate = 0.01                     # Pirate threat increase per second, threat is currently simple in number of pirate ships

    def __init__(self):
        self.ships = []

    def is_player(self):
        return False

    def ship(self):
        return None # multiple ? 

    def threat(self):
        return sum(ship.threat() for ship in self.ships)
    
    def spawn(self, space, max_threat, models, spawn_range, center):
        new_threat = max_threat- self.threat()
        while new_threat > 0:
            ship = Ship(space, random.choice(models), self)
            ship.loot.append(Treasure(int(ship.sell_price() * Pirate.bounty_fraction)))
            if space.find_spawn(ship, center, spawn_range):
                space.add(ship)
                self.subscribe(ship)
                new_threat -= ship.threat()

    def subscribe(self, ship):
        self.ships.append(ship)

    def unsubscribe(self, ship):
        self.ships.remove(ship)
                          
    def update(self, delta):
        pass

    def pay(self, earned):
        return None

    def respawn(self, dt:float, old_ship):
        pass
    
    def eject(self, ship):
        self.unsubscribe(ship)