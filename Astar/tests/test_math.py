from star_math import *
from pyglet.math import Vec2

def test_dot_product():
    assert dot_product((2,3), (4,5)) == 23

def test_collision():
    assert collision(Vec2(2,0), 0, Vec2(-1.0), Vec2(0,0), 1, Vec2(0,0)) == 1.0  # horizontal
    assert collision(Vec2(2,0), 0.5, Vec2(-1.0), Vec2(0,0), 1, Vec2(0,0)) == 0.5  # big object
    assert collision(Vec2(2,0), 0, Vec2(-2.0), Vec2(0,0), 1, Vec2(0,0)) == 0.5  # horizontal fast
    assert collision(Vec2(0,2), 0, Vec2(0,-1), Vec2(0,0), 1, Vec2(0,0)) == 1.0  # vertical
    assert collision(Vec2(2,0), 0, Vec2( 1.0), Vec2(0,0), 1, Vec2(0,0)) is None # behind
    assert collision(Vec2(0,0), 0, Vec2( 1.0), Vec2(0,0), 1, Vec2(0,0)) == 0.0  # inside
    assert collision(Vec2(2,0), 0, Vec2(-1.0), Vec2(0,0), 1, Vec2(-0.5,0)) == 2.0  # catch up
    assert collision(Vec2(2,0), 0, Vec2(-1.0), Vec2(0,0), 1, Vec2(-1, 0)) is None  # same speed
     
