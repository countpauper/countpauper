from weapon import Weapon

def test_weapon_fires_when_triggered():
    weapon = Weapon("bow", 1.0)
    assert weapon.fire(1.0) is None 
    weapon.trigger()
    assert weapon.fire(0.1) is not None 
    weapon.release()
    assert weapon.fire(1.0) is None 

def test_weapon_fire_rate():
    weapon = Weapon("catapult", 1.0)
    weapon.trigger()
    assert weapon.fire(0.1)
    assert not weapon.fire(0.8)
    assert weapon.fire(0.5)
    assert not weapon.fire(0.3)
    assert weapon.fire(0.3)

def test_weapon_coolsdown_before_triggered():
    weapon = Weapon("slingshot", 1.0)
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
