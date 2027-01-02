from model import Model
from weapon import Design
from body import Body
from control import Control
from weapon import Weapon
from loot import Kill
from explosion import Explosion
from fader import Fader
from banner import Banner
from arcade import color    
from pyglet.math import Vec2, clamp
from star_math import shortest_delta_deg, rotate, angle2rad
import math

class Ship(Body):   

    refund_fraction = 0.5
    weapon_functions = { 
        Weapon.FUNCTION_FIRE1: [0,1],
        Weapon.FUNCTION_FIRE2: [2],
        Weapon.FUNCTION_FIRE3: [3]
    }

    def __init__(self, space, model, pilot=None, position=Vec2(0,0), angle=0):
        self.space = space
        self.model = model
        self.pilot = pilot
        self.loot = [Kill(self)]
        super(Ship,self).__init__(texture=self.model.texture(pilot and pilot.is_player()), 
                                  position=position, angle=angle)
        self.weapons = [None] * 5
        self.set_model(model)
        self.engine_player=Fader()
        self.collision_sound = Model.collision_sound
        
    def set_model(self, model):
        self.model = model
        self.texture = self.model.texture(self.pilot and self.pilot.is_player())
        self.scale = 1.0 
        self.radius = self.model.radius
        self.hitpoints = self.model.armor
        if self.pilot and self.pilot.is_player():
            self.hitpoints = 1e9    ## hack to test luring pirates
        self.weapons = [None] * 5
        if model.weapon:
            model.weapon.award(self, 1)
        self.thrusters = {
            thruster: False for thruster in self.model.thrusters
        }
        self.velocity = Vec2(0,0)

    def owner(self):
        return self
    
    def joy(self, fn, force, delta):
        if fn==Control.FUNCTION_HORIZONTAL:
            degrees = self.model.rotation(force / delta)
            degrees *= delta
            self.turn_right(degrees)
            return True
        else:
            return False

    def aim(self, angle, delta):
        delta_angle = shortest_delta_deg(self.angle, angle)
        self.turn_right(clamp(delta_angle, -self.model.rotation_speed * delta, self.model.rotation_speed*delta))

    def thrust(self, velocity, delta):
        delta_velocity = (velocity - self.velocity)
        forward_dv = rotate(delta_velocity, angle2rad(-self.angle))
        thrust = self.model.clamp_acceleration(forward_dv)
        acceleration_vector = rotate(thrust, angle2rad(self.angle))
        self.velocity += acceleration_vector * delta

    def mass(self):
        return self.model.mass()    # carried ammo mass is negligeble 

    def elasticity(self):
        return self.model.elasticity 

    def brittleness(self):
        return self.model.brittleness 
    
    def hurt(self, who, *damage):
        self.hitpoints -= sum(damage)
        if self.hitpoints <= 0: 
            return True
        self.pilot.attacked(who)
        return False

    def destroy(self, who, space):
        if self.sprite_lists:
            self.kill()
            space.add(Explosion(self.position, radius=self.radius*5, owner=who, duration=1.5))

        if who:
            self.award_loot(who, space)
        self.hitpoints = 0
        if self.pilot:
            self.pilot.eject(self)
        for weapon in self.weapons:
            if weapon is not None:
                weapon.release()            
        self.thrusters={thruster: False for thruster in self.thrusters}

    def award_loot(self, to, space):
        msgs = []
        for loot in self.loot:
            msg = loot.award(to, self.mass())
            if msg:
                msgs.append(msg)

        if msgs:
            space.add_overlay(Banner(self.position, '\n'.join(msgs), 3.14159, color.GOLD))


    def update(self, delta):
        for thruster, triggered in self.thrusters.items(): 
            if triggered: 
                self.accelerate(self.model.thrusters[thruster].acceleration * delta)
        self.velocity *= (1.0-self.model.friction * delta)

        global space
        for weapon in self.weapons:
            if weapon: 
                if projectile:= weapon.fire(delta, self):
                    self.space.add(projectile)
        if self.engine_player:
            # clicking self.engine_player.pitch(self.velocity_pitch())
            if not self.engine_player.update(delta):
                self.engine_player = None


    def get_weapons_by_function(self, function):
        if weapon_slots := Ship.weapon_functions.get(function):
            return [self.weapons[slot] for slot in weapon_slots if self.weapons[slot]]
        else:
            return []

    def trigger(self, function):
        if weapons := self.get_weapons_by_function(function):
            for weapon in weapons:
                weapon.trigger()
            return True 

        elif function in self.thrusters:
            self.thrusters[function] = True
            if self.engine_player is None:
                self.engine_player = Fader(self.model.thrusters[function].sound, 
                                           loop=True,
                                           position=self)
            else:
                self.engine_player.fade(1.0)
            return True        
        elif function == Model.FUNCTION_DESTRUCT:
            global space
            self.destroy(self.owner(), self.space)
            return True
        elif function == Model.FUNCTION_CHEAT and self.pilot:
            self.pilot.pay(10000)
            return True
        return False
        
    def velocity_pitch(self):
        return  math.pow(self.velocity.length(), 0.2)
    
    def release(self, function):
        if weapons := self.get_weapons_by_function(function):
            for weapon in weapons:
                weapon.release()
            return True
        elif function in self.thrusters:
            self.thrusters[function] = False
            if all(not on for on in self.thrusters.values()):
               self.engine_player.fade_out(-2.0)
            return True 
        else:
            return False    

    def has(self, item):
        if isinstance(item, Model):
            if item==self.model:
                return [self] 
        elif isinstance(item, Design):
            if slots:=self.model.compatible_slots(item):
                return [weapon for slot in slots if (weapon:=self.weapons[slot]) and weapon.design==item]
        else:
            return [item] if item.full(self) else []

    def compatible(self, item):
        if isinstance(item, Model):
            return True 
        elif isinstance(item, Design):
            if self.model.compatible_slots(item):
                return True
            else:
                return False
        else:
            return True # Loot

    def upgrade_price(self, ware):
        price = ware.price()
        if isinstance(ware, Design):
            price -= sum(
                weapon.sell_price()
                for slot in self.model.compatible_slots(ware)
                if (weapon := self.weapons[slot]) is not None
            )
        elif isinstance(ware, Model):
            return ware.price() - self.sell_price()
        return price

    def health_fraction(self):
        return float(self.hitpoints) / float(self.model.armor)
            
    def repair(self, hitpoints):
        repair = min(self.model.armor - self.hitpoints, hitpoints)
        self.hitpoints += repair
        return repair 

    def respawn(self):
        ship = Ship(self.space, self.model, self.pilot)
        ship.weapons = [None if old_weapon is None else Weapon(old_weapon.design, old_weapon.slot) for old_weapon in self.weapons]
        spawn_distance=500
        while not self.space.find_spawn(ship, self.position, range(spawn_distance)):
            spawn_distance += 500
        self.space.add(ship)
        return ship
    
    def remove(self, item):
        if item is self:
            self.set_model(Model.default)
        elif isinstance(item, Design):
            self.weapons = [None if weapon and weapon.design is item else weapon for weapon in self.weapons]
        else:
            self.weapons = [None if weapon is item else weapon for weapon in self.weapons]

    def sell_price(self):
        return int(Ship.refund_fraction * self.model.price()) + sum(weapon.sell_price() for weapon in self.weapons if weapon and 
                                       weapon.design is not self.model.weapon)
