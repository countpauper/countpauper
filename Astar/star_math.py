from pyglet.math import Vec3, Vec2, Mat3
import math 
import random

atanhalf = math.atanh(0.5)

def sigmoid(x, half=atanhalf):
    return math.tanh(x * atanhalf / half)

def from_homogeneous(v3: Vec3)->Vec2:
    return Vec2(v3.x/v3.z, v3.y/v3.z)

def rotate(v, angle: float) -> Vec2:
    return from_homogeneous(Mat3().rotate(angle) @ Vec3(v[0], v[1], 1.0))

def dot_product(v0, v1) -> float:
    return sum(e0*e1 for e0,e1 in zip(v0,v1))

def collision(p0, r0:float, v0, p1, r1:float, v1) -> float|None:
    """Compute the time(sec) before an object at p0 with radius r0 and traveling at velocity v0
    hits an object at p1, with radius r1, travling at v1. If it never hits None is returned."""
    p = p0 - p1     # position of 0 relative to 
    r = r0 + r1     # total radius 
    v = v0 - v1     # velocity of 0 relative to 1 

    a = v.length_squared()
    if a == 0:
        return 0 if p.length_squared() <= r * r else None

    b = 2 * dot_product(p, v)
    c = p.length_squared() - r * r
    D = b * b - 4 * a * c

    if D < 0:
        return None 
    elif D == 0:
        t = -b / (2 * a)
        return t if t >= 0 else None
    else:
        sqrt_D = math.sqrt(D)
        t1 = (-b - sqrt_D) / (2 * a)
        t2 = (-b + sqrt_D) / (2 * a)
        if t1 >= 0:
            return t1    # in front
        if t2 < 0:
            return None  # behind
        else:
            return 0     # inside 

def first_collision(a, sprites, threshold: float):
    """Compute the first sprite that a will collide with and the time until the collision
    if below threshold. The object a and each sprite must have a vector position and velocity and a radius.
    If a will not hit any object before the threshold None,threshold is returned."""
    first = None, threshold
    for b in sprites: 
        if (radius:=b.radius) and b is not a:
            hit = collision(Vec2(*a.position), a.radius, a.velocity, 
                        Vec2(*b.position), radius, b.velocity)
            if hit is not None:
                if hit < first[1]:
                    first = b, hit 
    return first

def bounce(mass1: float, velocity1, mass2:float, velocity2, normal, elasticity:float=1.0):
    """Return the resulting velocity of an object with mass1 and velocity1 hitting
    an object with mass2 and velocity2 at the normal impact vector and a combined
    collision elasticity (between 0 and 1.0).
    The vectors can be Vec2 or Vec3, but they must all be the same."""
    if normal.length_squared()==0:
        return velocity1 
    if mass1==0:
        return velocity1 *0
    if mass2==0:
        return velocity1 
    
    v_rel = velocity1 - velocity2
    vn = v_rel.dot(normal)

    if vn >= 0.0:
        return velocity1

    j = ((1.0 + elasticity) * vn) / ((1.0 / mass1) + (1.0 / mass2))
    return velocity1 - normal * (j / mass1)

def random_vector(size) -> Vec2:
    """Give a random vector of length size"""
    direction = random.uniform(-180.0, 180.0)
    return rotate((size, 0), direction)

def lerp(fraction:float, a, b):
    """Linear interpolation between a and b. will clamp if fraction<0 or fraction>1. 
    a and b can (both) be iterable, in which case a tuple is returned with interpolated elements"""
    if hasattr(a,"__iter__"):
        return tuple(lerp(fraction, ea, eb) for ea, eb in zip(a,b))
    elif fraction <= 0:
        return a
    elif fraction >= 1:
        return b
    else:
        return a*(1.0-fraction) + b*fraction

def steer_to(p0, v0, p1) -> float:
    v = (p1 - p0).normalize()
    velocity = Vec2(v0[0], v0[1])
    vel = velocity.normalize()

    # 2D cross product gives the sine (direction), dot product gives the cosine
    cross = vel.x * v.y - vel.y * v.x
    return  math.atan2(cross, vel.dot(v))
