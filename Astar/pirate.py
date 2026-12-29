from model import Model 
from ship import Ship
from loot import Treasure
from star_math import rad2angle
from pyglet.math import Vec2
import random


class Pirate:
    spawn_radius = (3000, 5000)     # Spawn min and max distance from camera 
    max_radius = Model.max_radius   # Largest pirate radius, used for spawn radius margin
    bounty_fraction = 0.1           # fraction of sell price of pirate ship awarded as bounty loot
    rate = 0.01                     # Pirate threat increase per second, threat is currently simple in number of pirate ships

    def __init__(self, space, model):
        self._ship = Ship(space, model, self)
        self._ship.loot.append(Treasure(int(self._ship.sell_price() * Pirate.bounty_fraction)))
        self._velocity_setpoint = Vec2(0,0)
        self.angle_setpoint = None

    def _pick_target(self, targets):
        if near_targets:=[t for t in targets if Vec2(*t.position).distance(self._ship.position)<1000.0]:
            return near_targets[0]
        else:
            return None

    def is_player(self):
        return False

    def ship(self):
        return self._ship 

    def threat(self):
        return 1    # TODO compute from price or model/weapon threat (which should be correlated)

    def ai(self, targets):
        if not self._ship:
            return 
        
        if target:=self._pick_target(targets):
            target_vector = target.position - self._ship.position
            target_distance = target_vector.length() 
            if target_distance >= self._ship.radius + target.radius:
                target_rad = target_vector.heading()
                # TODO aim should lead by projectile time (distance/speed) and target velocity
                self.angle_setpoint = rad2angle(target_rad)
            desired_distance = 100      # TODO based on weapon, more for explosives 
            delta_distance = target_distance - desired_distance 
            if delta_distance > 0 :
                desired_speed = min(100, delta_distance)
            else:
                desired_speed = max(-100, delta_distance)
            self.velocity_setpoint = target_vector.normalize() * desired_speed
        else:
            self.velocity_setpoint = Vec2(0,0)
            self.angle_setpoint = None

    def fly(self, delta): 
        if not self._ship:
            return 
        if self.angle_setpoint is not None:
            self._ship.aim(self.angle_setpoint, delta)
        if self.velocity_setpoint is not None:
            self._ship.thrust(self.velocity_setpoint, delta)

    def pay(self, earned):
        return None

    def respawn(self, dt:float, old_ship):
        pass
    
    def eject(self, ship):
        self._ship = None

class PirateFaction:

    def __init__(self):
        self.members = []

    def threat(self):
        return sum(member.threat() for member in self.members)
    
    def spawn(self, space, max_threat, models, spawn_range, center):
        new_threat = max_threat- self.threat()
        while new_threat > 0:
            pirate = Pirate(space, random.choice(models))
            if space.find_spawn(pirate.ship(), center, spawn_range):
                space.add(pirate.ship())
                self.subscribe(pirate)
                new_threat -= pirate.threat()

    def subscribe(self, member):
        self.members.append(member)

    def unsubscribe(self, member):
        self.members.remove(member)

    def update(self, space, delta):
        # TODO make target detection more efficient and more fair (visual radius/line of sight of each pirate) and with memory/last position
        targets = [body for body in space.sprites if isinstance(body, Ship) and body.pilot.is_player()]
        members = self.members[:]
        while members:
            pirate = members.pop()
            if pirate.ship():
                pirate.ai(targets)
                pirate.fly(delta)
            else:
                self.unsubscribe(pirate)
