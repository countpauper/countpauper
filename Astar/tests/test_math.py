from star_math import *
from pyglet.math import Vec2
import math
from pytest import approx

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
     
def test_bounce():
    assert bounce(1, Vec2(1,0), math.inf, Vec2(0,0), Vec2(-1,0), 1.0) == Vec2(-1,0)      # perfect elastic  bounce
    assert bounce(1, Vec2(1,0), math.inf, Vec2(0,0), Vec2(-1,0), 0.0) == Vec2(0,0)  # inelastic
    assert bounce(1, Vec2(1,0), math.inf, Vec2(0,0), Vec2(-1,0), 0.5) == Vec2(-0.5,0)  # partially elastic
    assert bounce(math.inf, Vec2(1,0), 1, Vec2(0,0), Vec2(-1,0)) == Vec2(1,0)       # run over
    assert bounce(1, Vec2(1,0), 1, Vec2(0,0), Vec2(0,1)) == Vec2(1,0)               # skid along 
    assert bounce(1, Vec2(1,-1), math.inf, Vec2(0,0), Vec2(0, 1)) == Vec2(1,1)      # Angle of incidence 
    assert bounce(1, Vec2(1,0), 1, Vec2(0,0), Vec2(-1,0)) == Vec2(-0, 0)            # Newton's cradle 
    assert bounce(1, Vec2(1,0), 3, Vec2(0,0), Vec2(-1,0)) == Vec2(-0.5, 0)          # share momentum by weight 
    assert bounce(1, Vec2(1,0), 1, Vec2(0,0), Vec2(0,0)) == Vec2(1,0)               # not normal 
    assert bounce(1, Vec2(1,1), 1, Vec2(1,-1), Vec2(-1,0)) == Vec2(1,1)             # no relative along normal 
    assert bounce(0, Vec2(1,0), 1, Vec2(0, 0), Vec2(-1,0)) == Vec2(0, 0)            # no mass
    assert bounce(1, Vec2(0,1), 0, Vec2(0, 0), Vec2(0,-1)) == Vec2(0,1)             # no obstacle 

def test_random_vector():
    assert random_vector(1).length() == approx(1.0)
    assert random_vector(0.5).length() == approx(0.5) 

def test_lerp():
    assert lerp(0.0, -1.0, 1.0) == -1.0
    assert lerp(1.0, -1.0, 1.0) ==  1.0
    assert lerp(0.5, -1.0, 1.0) ==  0.0
    assert lerp(-0.1, 0.0, 1.0) ==  0.0
    assert lerp(1.1, 0.0, 1.0) ==  1.0
    assert lerp(0.5, (200,0, 50), (0,200,100)) == (100, 100, 75)

def test_sigmoid():
    assert sigmoid(0) == approx(0.0)
    assert sigmoid(100.0, 100.0) == approx(0.5)
    assert sigmoid(-100.0, 100.0) == approx(-0.5) 
    assert sigmoid( 100.0, -100.0) == approx(-0.5) 
    assert sigmoid(math.inf) == approx(1.0)
