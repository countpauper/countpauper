from weapon import Weapon, Design

def test_weapon_fires_when_triggered():
    weapon = Weapon(Design(rate=1.0))
    assert weapon.fire(1.0) is None 
    weapon.trigger()
    assert weapon.fire(0.1) is not None 
    weapon.release()
    assert weapon.fire(1.0) is None 

def test_weapon_fire_rate():
    weapon = Weapon(Design(rate=1.0))
    weapon.trigger()
    assert weapon.fire(0.1)
    assert not weapon.fire(0.8)
    assert weapon.fire(0.5)
    assert not weapon.fire(0.3)
    assert weapon.fire(0.3)

def test_weapon_slow_rate():
    weapon = Weapon(Design(rate=0.2))
    weapon.trigger()
    assert weapon.fire(0.1)
    assert not weapon.fire(3.9)
    assert weapon.fire(2.0)

def test_weapon_charge_delay():
    weapon = Weapon(Design(charge=0.5))
    weapon.trigger()
    assert not weapon.fire(0.1)
    assert weapon.fire(0.5)
    assert not weapon.fire(0.5)
    assert weapon.fire(0.45)

def test_weapon_coolsdown_before_triggered():
    weapon = Weapon(Design(rate=1.0))
    weapon.trigger()
    assert weapon.fire(0.1)
    weapon.release()
    assert not weapon.fire(0.1)
    weapon.trigger()
    assert not weapon.fire(0.1)
    weapon.release()
    assert not weapon.fire(1.7)
    weapon.trigger()
    assert weapon.fire(0.0)
