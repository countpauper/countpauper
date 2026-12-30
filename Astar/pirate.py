from model import Model 
from ship import Ship
from loot import Treasure
from control import Dummy
from star_math import rad2angle, first_collision
from pyglet.math import Vec2
import random


class Pirate(Dummy):
    spawn_radius = (3000, 5000)     # Spawn min and max distance from camera 
    max_radius = Model.max_radius   # Largest pirate radius, used for spawn radius margin
    bounty_fraction = 0.1           # fraction of sell price of pirate ship awarded as bounty loot
    rate = 0.01                     # Pirate threat increase per second, threat is currently simple in number of pirate ships

    def __init__(self, space, model):
        self._ship = Ship(space, model, self)
        self._ship.loot.append(Treasure(int(self._ship.sell_price() * Pirate.bounty_fraction)))
        self._velocity_setpoint = Vec2(0,0)
        self.angle_setpoint = None
        self.trigger_setpoint = dict()
        self.reaction_speed = 2.5    # determines desired speed limit and obstacle avoidance 
        self.engage_distance = 1000.0 
        self.escape_vector = None 
        self.name = "pirate"
    
    def arm(self, weapon_designs):
        if weapon_designs and (design:=random.choice(weapon_designs)):
            design.award(self.ship(), 1)

    def _pick_target(self, targets):
        if near_targets:=[t for t in targets if Vec2(*t.position).distance(self._ship.position) <= self.engage_distance]:
            return near_targets[0]
        else:
            return None

    def threat(self):
        return 1    # TODO compute from price or model/weapon threat (which should be correlated)

    def ai(self, targets):
        if not self._ship:
            return 
        if self.escape_vector is not None: 
            self.escape(self.escape_vector)
        elif target:=self._pick_target(targets):
            self.attack(target)
        else:
            self.loiter()

    def escape(self, vector):
        # TODO avoid obstacles or destroy 
        self.angle_setpoint = rad2angle(vector.heading())
        # TODO wait to turn roughly to setpoint 
        self.velocity_setpoint = vector * 100.0
        self.velocity_setpoint += self.obstacle_avoidance()
        self.hold_fire()

    def attack(self, target):
        target_vector = target.position - self._ship.position
        target_distance = target_vector.length() 
        if target_distance >= self._ship.radius + target.radius:
            target_rad = target_vector.heading()
            # TODO aim should/could lead by projectile time (distance/speed) and target velocity
            # but this is the only grace the player gets now so perhaps scale it with difficulty/pilot skill
            self.angle_setpoint = rad2angle(target_rad)
        desired_distance = 100                  # TODO based on weapon, more for explosives 
        delta_distance = target_distance - desired_distance 
        brake_time = -self.reaction_speed        # Don't go faster than can brake in reaction speed
        desired_speed = self._ship.model.clamp_acceleration(Vec2(delta_distance / brake_time, 0))[0] * brake_time
        self.velocity_setpoint = target_vector.normalize() * desired_speed
        self.velocity_setpoint += self.obstacle_avoidance()
        for function in Ship.weapon_functions:
            self.trigger_setpoint[function] = self.firing_solution(function, target_vector, target.radius)    

    def loiter(self):
        self.velocity_setpoint = Vec2(0, 0)
        self.angle_setpoint = None
        self.hold_fire()

    def hold_fire(self):
        for function in Ship.weapon_functions:
            self.trigger_setpoint[function] = False

    def firing_solution(self, function, target_vector, target_radius):
        if not self._ship:
            return False
        if weapons:= self._ship.get_weapons_by_function(function):
            distance = target_vector.length() 
            for weapon in weapons:
                if int(distance-target_radius) in weapon.safe_range():
                    return True
        return False 
        
    def fly(self, delta): 
        if not self._ship:
            return 
        if self.angle_setpoint is not None:
            self._ship.aim(self.angle_setpoint, delta)
        if self.velocity_setpoint is not None:
            self._ship.thrust(self.velocity_setpoint, delta)
        for fn, trigger in self.trigger_setpoint.items():
            if trigger: 
                self._ship.trigger(fn)
            else:
                self._ship.release(fn)

    def obstacle_avoidance(self):
        if (ship:=self._ship) and (space:=self._ship.space):
            collision, delta = first_collision(ship, space.sprites, self.reaction_speed)
            if collision is not None:
                collision_vector = collision.position - ship.position
                avoidance_vector = Vec2(collision_vector.y, collision_vector.x)
                dot = ship.velocity.normalize().dot(avoidance_vector.normalize())
                avoidance_vector -= ship.velocity * dot
                return avoidance_vector
        return Vec2(0,0)
    
    def attacked(self, by):
        if isinstance(by, Ship) and by is not self.ship():
            self.escape_vector = None 

    def kill(self, victim):
        if self._ship:
            self.escape_vector = (self._ship.position - victim.position).normalize()
    
    def eject(self, ship):
        self._ship = None

class PirateFaction:

    def __init__(self):
        self.members = []

    def threat(self):
        return sum(member.threat() for member in self.members)
    
    def spawn(self, space, max_threat, wares, spawn_range, center):
        new_threat = max_threat- self.threat()
        while new_threat > 0:
            pirate = Pirate(space, random.choice(wares['ships']))
            if space.find_spawn(pirate.ship(), center, spawn_range):
                pirate.arm(wares['double'])
                pirate.arm(wares['primary'])
                pirate.arm(wares['secondary'])
                pirate.arm(wares['tertiary'])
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
                if pirate.ship().despawn_distant(Pirate.spawn_radius[1]):
                    self.unsubscribe(pirate)
                else:
                    pirate.ai(targets)
                    pirate.fly(delta)
            else:
                self.unsubscribe(pirate)
