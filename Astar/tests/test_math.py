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
    assert collision(Vec2(-6.47, -17.79), 0, Vec2(298e6, 0), Vec2(0, 0), 16.5, Vec2(0, 0)) is None
    assert collision(Vec2(-100, -16.50001), 0, Vec2(298e6, 0), Vec2(0, 0), 16.5, Vec2(0, 0)) is None
     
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

def test_repulsion():
    pa = Vec2(0, 0)
    va = Vec2(0.5, 0)
    safe_distance=10
    ra = 1
    rb = 1

    touching = repulsion(pa, va, ra, Vec2(2, 0), Vec2(-4.5, 0), rb, safe_distance)
    close = repulsion(pa, va, ra, Vec2(4, 0), Vec2(-1.5, 0), rb, safe_distance)
    far = repulsion(pa, va, ra, Vec2(18, 0), Vec2(-1.5, 0), rb, safe_distance)
    very_far = repulsion(pa, va, ra, Vec2(1e12, 0), Vec2(-1.5, 0), rb, safe_distance)
    faster = repulsion(pa, va, ra, Vec2(4, 0), Vec2(-3.5, 0), rb, safe_distance)
    moving_away = repulsion(pa, va, ra, Vec2(4, 0), Vec2(2.5, 0), rb, safe_distance)
    
    assert touching.x >= (4.5 + va.x)
    assert close.x > 0
    assert close.y == approx(0)
    assert far.length() < close.length()
    assert very_far.length() == approx(0, abs=1e-8)
    assert faster.length() > close.length()
    assert moving_away.length() < close.length()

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

def test_rad2deg():
    assert rad2deg(0) == 0
    assert rad2deg(math.pi) == 180.0
    assert rad2deg(-0.5 * math.pi) == approx(-90.0)

def test_deg2rad():
    assert deg2rad(0) == 0
    assert deg2rad(180.0) == math.pi
    assert deg2rad(-90) == approx(-0.5 * math.pi)

def test_rad2angle():
    assert rad2angle(0) == 90
    assert rad2angle(0.5 * math.pi) == 0
    assert rad2angle(math.pi) == -90
    assert rad2angle(-0.5 * math.pi) == 180.0
