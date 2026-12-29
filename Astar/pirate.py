from model import Model 

class Pirate:
    spawn_radius = (3000, 5000)
    max_radius = Model.max_radius

    def is_player(self):
        return False

    def ship(self):
        return None # multiple ? 
    
    def update(self, delta):
        pass

    def pay(self, earned):
        return None

    def respawn(self, dt:float, old_ship):
        pass
    
    def eject(self, ship):
        pass
