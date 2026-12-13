from arcade import SpriteList
from pyglet.math import Vec2
from projectile import Projectile
from ammunition import Ammunition

def test_projectile_removes_itself_from_sprite_list_after_lifetime():
    ammo = Ammunition(texture=None, life=1.0)
    projectile = Projectile(ammo, Vec2(0, 0), 0, Vec2(0, 0), None)
    sprites = SpriteList(use_spatial_hash=False)
    sprites.append(projectile)

    projectile.update(0.5)
    assert projectile in sprites

    projectile.update(0.5)
    assert projectile not in sprites

