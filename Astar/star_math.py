from pyglet.math import Vec3, Vec2

def from_homogeneous(v3):
    return Vec2(v3.x/v3.z, v3.y/v3.z)


def collision(p0, r0, v0, p1, r1, v1):
    distance = (p1- p0).length()
    if distance < r0+r1:
        return 0
    return None 


