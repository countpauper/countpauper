from pyglet.math import Vec3, Vec2, Mat3
import math 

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

    b = 2* dot_product(p, v)
    c = p.length_squared() - r * r
    D = b*b - 4*a*c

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

def first_collision(a, sprites):
    first = None 
    for b in sprites: 
        if (radius:=b.radius) and b is not a:
            hit = collision(Vec2(*a.position), a.radius, a.velocity, 
                        Vec2(*b.position), radius, b.velocity)
            if hit is not None:
                if first is None or hit < first[1]:
                    first = b, hit 
    if first is None:
        return None 
    else:
        return first

