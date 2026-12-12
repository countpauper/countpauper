from pyglet.math import Vec3, Vec2, Mat3
import math 
import random

def from_homogeneous(v3):
    return Vec2(v3.x/v3.z, v3.y/v3.z)

def rotate(v, angle):
    return from_homogeneous(Mat3().rotate(angle) @ Vec3(v[0], v[1], 1.0))

def dot_product(v0, v1):
    return sum(e0*e1 for e0,e1 in zip(v0,v1))

def collision(p0, r0, v0, p1, r1, v1):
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

def first_collision(a, sprites, threshold):
    first = None, threshold
    for b in sprites: 
        if (radius:=b.radius) and b is not a:
            hit = collision(Vec2(*a.position), a.radius, a.velocity, 
                        Vec2(*b.position), radius, b.velocity)
            if hit is not None:
                if hit < first[1]:
                    first = b, hit 
    return first

def bounce(mass1, velocity1, mass2, velocity2, normal, elasticity=1.0):
    if normal.length_squared()==0:
        return velocity1 
    if mass1==0:
        return Vec2(0,0)
    if mass2==0:
        return velocity1 
    
    v_rel = velocity1 - velocity2
    vn = v_rel.dot(normal)

    if vn >= 0.0:
        return velocity1

    j = ((1.0 + elasticity) * vn) / ((1.0 / mass1) + (1.0 / mass2))
    return velocity1 - normal * (j / mass1)

def random_vector(size):
    """Give a random vector of length size"""
    direction = random.uniform(-180.0, 180.0)
    return rotate((size, 0), direction)

def overlap(c1, s1, circles):
    """Compute whether there is an overlap between circle c1,s1 and any of the circles [(c2,s2), ...]"""
    for c2,s2 in circles:
        if c2 is None:
            continue
        s = s1 + s2
        if (c2-c1).length_squared() < s*s:
            return (c2, s2)
    return None
