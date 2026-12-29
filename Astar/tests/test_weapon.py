from weapon import Weapon, Design
from ship import Ship
from model import test
import math

def test_weapon_fires_when_triggered():
    ship = Ship(None, test)
    weapon = Weapon(Design(rate=1.0))
    assert weapon.fire(1.0, ship) is None 
    weapon.trigger()
    assert weapon.fire(0.1, ship) is not None 
    weapon.release()
    assert weapon.fire(1.0, ship) is None 

def test_weapon_fire_rate():
    ship = Ship(None, test)
    weapon = Weapon(Design(rate=1.0, speed=100.0))
    weapon.trigger()
    assert weapon.fire(0.1, ship)
    assert not weapon.fire(0.8, ship)
    assert weapon.fire(0.5, ship)
    assert not weapon.fire(0.3, ship)
    assert weapon.fire(0.3, ship)

def test_weapon_slow_rate():
    ship = Ship(None, test)
    weapon = Weapon(Design(rate=0.2, speed=100.0))
    weapon.trigger()
    assert weapon.fire(0.1, ship)
    assert not weapon.fire(3.9, ship)
    assert weapon.fire(2.0, ship)

def test_weapon_charge_delay():
    ship = Ship(None, test)
    weapon = Weapon(Design(charge=0.5, speed=100.0))
    weapon.trigger()
    assert not weapon.fire(0.1, ship)
    assert weapon.fire(0.5, ship)
    assert not weapon.fire(0.5, ship)
    assert weapon.fire(0.45, ship)

def test_weapon_coolsdown_before_triggered():
    ship = Ship(None, test)
    weapon = Weapon(Design(rate=1.0, speed=100.0))
    weapon.trigger()
    assert weapon.fire(0.1, ship)
    weapon.release()
    assert not weapon.fire(0.1, ship)
    weapon.trigger()
    assert not weapon.fire(0.1, ship)
    weapon.release()
    assert not weapon.fire(1.7, ship)
    weapon.trigger()
    assert weapon.fire(0.0, ship)


def test_energy_weapon_coolsdown():
    ship = Ship(None, test)
    weapon = Weapon(Design(rate=1.0, speed=math.inf, life=0.5))
    weapon.trigger()
    assert weapon.fire(0.2, ship)
    assert not weapon.fire(0.3, ship)
    assert not weapon.fire(0.4, ship)
    assert weapon.fire(0.2, ship)
    
def test_energy_weapon_coolsdown_after_short_burst():
    ship = Ship(None, test)
    weapon = Weapon(Design(rate=1.0, speed=math.inf, life=0.5))
    weapon.trigger()
    assert weapon.fire(0.2, ship)
    assert not weapon.fire(0.1, ship)
    weapon.release()
    assert not weapon.fire(0.1, ship)
    weapon.trigger()
    assert weapon.fire(0.2, ship)
    assert not weapon.fire(0.1, ship)
